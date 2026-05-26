import time
from datetime import datetime, timezone
from io import StringIO

import pandas as pd
import requests

from leaderboard.config import DATASET_URL, REFRESH_SECONDS, REQUEST_TIMEOUT


_cache = {
    "df": None,
    "last_fetch": 0,
    "last_updated": None,
    "error": None,
}


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def str_rm_newlines(s):
    return str(s).replace("\n", " ").replace("\r", " ").strip()


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.loc[:, ~df.columns.astype(str).str.contains(r"^Unnamed", case=False, na=False)].copy()
    df.columns = [str_rm_newlines(c) for c in df.columns]

    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].astype(str).str.strip()

    df = df.dropna(how="all").copy()

    bad_tokens = {"", "nan", "none", "null", "<na>"}
    keep_mask = []
    for _, row in df.iterrows():
        vals = [str(v).strip().lower() for v in row.tolist()]
        keep_mask.append(any(v not in bad_tokens for v in vals))
    df = df[pd.Series(keep_mask, index=df.index)].copy()

    return df.reset_index(drop=True)


def identify_benchmark_columns(df: pd.DataFrame):
    excluded = {
        "rank", "aggregate", "average", "avg",
        "model", "model name", "name", "family", "provider",
        "organisation", "organization", "developer",
        "license", "licence", "notes", "comment", "comments",
        "url", "link", "model url", "hf link",
        "parameters", "params", "size", "open?"
    }

    numeric_cols = []
    for col in df.columns:
        series_num = pd.to_numeric(df[col], errors="coerce")
        if series_num.notna().mean() > 0.6:
            numeric_cols.append(col)

    benchmark_cols = [c for c in numeric_cols if c.strip().lower() not in excluded]

    if not benchmark_cols:
        benchmark_cols = [
            c for c in numeric_cols
            if c.strip().lower() not in {"rank", "aggregate", "average", "avg"}
        ]

    return benchmark_cols


def fetch_data(force=False):
    if (
        not force
        and _cache["df"] is not None
        and (time.time() - _cache["last_fetch"] < REFRESH_SECONDS)
    ):
        return _cache["df"], _cache["last_updated"], _cache["error"]

    try:
        r = requests.get(DATASET_URL, timeout=REQUEST_TIMEOUT)
        r.raise_for_status()

        df = pd.read_csv(StringIO(r.text))
        df = clean_dataframe(df)

        numeric_view = df.copy()
        for col in numeric_view.columns:
            numeric_view[col] = pd.to_numeric(numeric_view[col], errors="coerce")

        benchmark_cols = identify_benchmark_columns(df)

        if benchmark_cols:
            df["Average"] = numeric_view[benchmark_cols].mean(axis=1).round(2)
        else:
            df["Average"] = pd.NA

        avg_num = pd.to_numeric(df["Average"], errors="coerce")
        df["Rank"] = avg_num.rank(method="min", ascending=False).astype("Int64")

        preferred_front = ["Rank", "License", "Licence", "Model", "Model Name", "Average"]
        ordered = [c for c in preferred_front if c in df.columns]
        ordered += [c for c in df.columns if c not in ordered]
        df = df[ordered]

        if "Rank" in df.columns:
            df = df.sort_values(by="Rank", ascending=True, na_position="last").reset_index(drop=True)

        df = df.fillna("")

        _cache["df"] = df
        _cache["last_fetch"] = time.time()
        _cache["last_updated"] = now_iso()
        _cache["error"] = None

        return df, _cache["last_updated"], None

    except Exception as e:
        error_msg = str(e)
        if _cache["df"] is not None:
            _cache["error"] = error_msg
            return _cache["df"], _cache["last_updated"], error_msg
        return pd.DataFrame(), "Error", error_msg
