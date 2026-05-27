import pandas as pd

from leaderboard.config import ALL_SENTINEL, DEFAULT_SORT
from leaderboard.i18n import (
    get_all_labels,
    get_license_values,
    get_raw_license_value,
    get_table_headers,
    get_text,
)


def get_license_col(df: pd.DataFrame):
    for c in ["License", "Licence"]:
        if c in df.columns:
            return c
    return None


def get_license_choices(df: pd.DataFrame):
    if df.empty:
        return [ALL_SENTINEL]

    license_col = get_license_col(df)
    if not license_col:
        return [ALL_SENTINEL]

    vals = (
        df[license_col].dropna()
        .astype(str)
        .str.strip()
        .replace("", pd.NA)
        .dropna()
        .unique()
        .tolist()
    )
    cleaned = [v for v in vals if str(v).strip().lower() not in {"nan", "none", "null", "<na>"}]
    return [ALL_SENTINEL] + sorted(cleaned)


def display_table_header(col, language):
    headers = get_table_headers(language)
    return headers.get(str(col).strip().lower(), str(col))


def display_license_value(value, language):
    formatted = format_cell(value)
    license_values = get_license_values(language)
    return license_values.get(formatted.strip().lower(), formatted)


def get_display_license_choices(license_choices, language):
    t = get_text(language)
    return [
        t.get("all_label", ALL_SENTINEL)
        if choice == ALL_SENTINEL
        else display_license_value(choice, language)
        for choice in license_choices
    ]


def license_filter_to_raw(value, license_choices):
    if value in [None, "", ALL_SENTINEL]:
        return ALL_SENTINEL

    value_text = str(value).strip()
    if value_text.lower() in get_all_labels():
        return ALL_SENTINEL

    for choice in license_choices:
        if str(choice).strip().lower() == value_text.lower():
            return choice

    raw_lookup = get_raw_license_value(value_text)
    if raw_lookup is None:
        return ALL_SENTINEL

    for choice in license_choices:
        if str(choice).strip().lower() == raw_lookup:
            return choice
    return ALL_SENTINEL


def get_display_sort_choices(sort_choices, language):
    return [(display_table_header(choice, language), choice) for choice in sort_choices]


def sort_choice_to_raw(value, sort_choices):
    if value in [None, ""]:
        return DEFAULT_SORT

    value_text = str(value).strip()
    for choice in sort_choices:
        if str(choice).strip().lower() == value_text.lower():
            return choice

    for choice in sort_choices:
        display_text = display_table_header(choice, "Gaeilge")
        if display_text.strip().lower() == value_text.lower():
            return choice

    return DEFAULT_SORT


def get_sort_choices(df: pd.DataFrame):
    if df.empty:
        return [DEFAULT_SORT]
    cols = list(df.columns)
    if DEFAULT_SORT in cols:
        return cols
    return [DEFAULT_SORT] + cols


def apply_filters(df, search, license_filter, sort_by, sort_dir):
    if df.empty:
        return df.copy()

    out = df.copy()

    if search:
        s = str(search).strip()
        if s:
            mask = out.apply(
                lambda row: row.astype(str).str.contains(s, case=False, na=False).any(),
                axis=1
            )
            out = out[mask]

    license_col = get_license_col(out)
    if license_col and license_filter not in [None, "", ALL_SENTINEL]:
        out = out[out[license_col].astype(str) == str(license_filter)]

    effective_sort = sort_by if sort_by in out.columns else DEFAULT_SORT
    ascending = (sort_dir == "Ascending")

    if effective_sort in out.columns:
        numeric_sort = pd.to_numeric(out[effective_sort], errors="coerce")
        if numeric_sort.notna().sum() > 0:
            out["_sort_key"] = numeric_sort
            out = out.sort_values("_sort_key", ascending=ascending, na_position="last")
            out = out.drop(columns=["_sort_key"])
        else:
            out = out.sort_values(effective_sort, ascending=ascending, na_position="last")

    return out.reset_index(drop=True)


def format_cell(val):
    if pd.isna(val):
        return ""
    sval = str(val).strip()
    if sval.lower() in {"nan", "none", "null", "<na>"}:
        return ""
    if isinstance(val, float):
        return f"{val:.2f}"
    return sval
