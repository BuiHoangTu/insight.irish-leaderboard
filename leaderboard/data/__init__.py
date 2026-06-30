import time
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from leaderboard.config import DATASET_PATH, REFRESH_SECONDS


WEIGHTED_AVERAGE_COL = "Weighted Average"

_cache = {
    "df": None,
    "last_fetch": 0,
    "last_updated": None,
    "error": None,
}


def file_updated_iso(path):
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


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
        "rank",
        "aggregate",
        "average",
        "weighted average",
        "weighted score",
        "avg",
        "model",
        "model name",
        "name",
        "family",
        "provider",
        "organisation",
        "organization",
        "developer",
        "license",
        "licence",
        "notes",
        "comment",
        "comments",
        "url",
        "link",
        "model url",
        "hf link",
        "parameters",
        "params",
        "size",
        "model size",
        "active params",
        "active param",
        "release date",
        "context window",
        "cost (input $/m)",
        "cost (output $/m)",
        "open?",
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


def saturation_weighted_average(
    df: pd.DataFrame,
    model_col: str = "model",
    benchmark_cols: list[str] | None = None,
    higher_is_better: dict[str, bool] | None = None,
    epsilon: float = 1e-9,
    missing_score_value: float | None = None,
) -> tuple[pd.DataFrame, pd.Series]:
    """
    Computes a saturation-adjusted weighted average:

        weight_b ∝ IQR(normalized_scores_b) * (1 - median(normalized_scores_b))

    Input df format:
        model | MMLU | GPQA | HumanEval | ...

    Returns:
        leaderboard: dataframe with normalized scores and final weighted_score
        weights: benchmark weights

    If missing_score_value is set, missing normalized benchmark scores use that value
    in the final weighted_score. If None, missing benchmark weights are renormalized
    per model.
    """
    df = df.copy()

    if benchmark_cols is None:
        benchmark_cols = [c for c in df.columns if c != model_col]

    if higher_is_better is None:
        higher_is_better = {c: True for c in benchmark_cols}

    norm = pd.DataFrame(index=df.index)

    for col in benchmark_cols:
        x = pd.to_numeric(df[col], errors="coerce")

        if not higher_is_better.get(col, True):
            x = -x

        min_x = x.min(skipna=True)
        max_x = x.max(skipna=True)

        if np.isclose(max_x, min_x):
            norm[col] = np.nan
        else:
            norm[col] = (x - min_x) / (max_x - min_x)

    raw_weights = {}

    for col in benchmark_cols:
        scores = norm[col].dropna()

        if len(scores) < 2:
            raw_weights[col] = 0.0
            continue

        iqr = scores.quantile(0.75) - scores.quantile(0.25)
        median = scores.median()
        raw_weights[col] = float(iqr * (1 - median))

    raw_weights = pd.Series(raw_weights)

    if raw_weights.sum() <= epsilon:
        weights = pd.Series(1 / len(benchmark_cols), index=benchmark_cols, dtype=float)
    else:
        weights = raw_weights / raw_weights.sum()

    if missing_score_value is None:
        weighted_scores = norm.mul(weights, axis=1).sum(axis=1, skipna=True)

        # Renormalize per row when some benchmark results are missing
        available_weight = norm.notna().mul(weights, axis=1).sum(axis=1)
        weighted_scores = weighted_scores / available_weight.replace(0, np.nan)
    else:
        weighted_scores = norm.fillna(missing_score_value).mul(weights, axis=1).sum(axis=1)

    leaderboard = pd.concat(
        [
            df[[model_col]],
            norm.add_suffix("_normalized"),
            weighted_scores.rename("weighted_score"),
        ],
        axis=1,
    ).sort_values("weighted_score", ascending=False)

    return leaderboard, weights


def fetch_data(force=False):
    if (
        not force
        and _cache["df"] is not None
        and (time.time() - _cache["last_fetch"] < REFRESH_SECONDS)
    ):
        return _cache["df"], _cache["last_updated"], _cache["error"]

    try:
        df = pd.read_csv(DATASET_PATH)
        df = clean_dataframe(df)

        numeric_view = df.copy()
        for col in numeric_view.columns:
            numeric_view[col] = pd.to_numeric(numeric_view[col], errors="coerce")

        benchmark_cols = identify_benchmark_columns(df)

        if benchmark_cols:
            benchmark_scores = numeric_view[benchmark_cols]
            df["Average"] = benchmark_scores.mean(axis=1).round(2)
            model_col = next((col for col in ["Model", "Model Name", "model"] if col in df.columns), df.columns[0])
            weighted_leaderboard, _weights = saturation_weighted_average(
                df,
                model_col=model_col,
                benchmark_cols=benchmark_cols,
            )
            weighted_score = weighted_leaderboard["weighted_score"].reindex(df.index)
            # Display on the same 0-100 scale as the benchmark columns.
            df[WEIGHTED_AVERAGE_COL] = (weighted_score * 100).round(2)
            ranking_leaderboard, _ranking_weights = saturation_weighted_average(
                df,
                model_col=model_col,
                benchmark_cols=benchmark_cols,
                missing_score_value=0,
            )
            rank_score = ranking_leaderboard["weighted_score"].reindex(df.index)
        else:
            df["Average"] = pd.NA
            df[WEIGHTED_AVERAGE_COL] = pd.NA
            rank_score = pd.Series(pd.NA, index=df.index)

        df["Rank"] = rank_score.rank(method="min", ascending=False).astype("Int64")

        preferred_front = [
            "Rank", "Model", "Model Name", "License", "Licence", WEIGHTED_AVERAGE_COL, "Average",
            "Release Date", "Context Window", "Cost (Input $/M)", "Cost (Output $/M)",
            "Model Size", "Active Param", "Active Params",
        ]
        ordered = [c for c in preferred_front if c in df.columns]
        ordered += [c for c in df.columns if c not in ordered]
        df = df[ordered]

        if "Rank" in df.columns:
            df = df.sort_values(by="Rank", ascending=True, na_position="last").reset_index(drop=True)

        df = df.fillna("")

        _cache["df"] = df
        _cache["last_fetch"] = time.time()
        _cache["last_updated"] = file_updated_iso(DATASET_PATH)
        _cache["error"] = None

        return df, _cache["last_updated"], None

    except Exception as e:
        error_msg = str(e)
        if _cache["df"] is not None:
            _cache["error"] = error_msg
            return _cache["df"], _cache["last_updated"], error_msg
        return pd.DataFrame(), "Error", error_msg
