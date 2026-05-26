import time
from datetime import datetime, timezone
from io import StringIO
from html import escape

import pandas as pd
import requests
import gradio as gr

# =========================
# CONFIG
# =========================
DATASET_URL = "https://docs.google.com/spreadsheets/d/1m1TI393z1Skgwa2YvAEMpR4ezZSDPbmdhhtOjCO6JD8/export?format=csv&gid=0"
REFRESH_SECONDS = 60
REQUEST_TIMEOUT = 10

CONTACT_EMAIL = "research@example.com"

LOGO_UDARAS = "https://udaras.ie/assets/uploads/2024/07/UnaG_CMYK.png"
LOGO_UCC = "https://aiforireland.ie/assets/ucc-BjvhBLG9.png"
LOGO_UL = "https://www.ul.ie/themes/custom/ul/logo.svg"

ALL_SENTINEL = "All"
DEFAULT_SORT = "Rank"
DEFAULT_DIRECTION = "Ascending"
DEFAULT_LANGUAGE = "English"

# =========================
# CACHE
# =========================
_cache = {
    "df": None,
    "last_fetch": 0,
    "last_updated": None,
    "error": None,
}

# =========================
# TEXT
# =========================
TEXTS = {
    "English": {
        "title": "Irish LLM Leaderboard",
        "subtitle": "Evaluating large language models on Irish-focused benchmarks.",
        "leaderboard_tab": "🏅 Leaderboard",
        "methodology_tab": "📘 Methodology",
        "submit_tab": "📌 Submit",
        "search_label": "Search",
        "search_placeholder": "Search model, benchmark, etc.",
        "license_label": "License",
        "sort_label": "Sort by",
        "order_label": "Sort direction",
        "language_label": "Language / Teanga",
        "refresh_label": "Manual Refresh",
        "rank_explanation": (
            "**Rank** is based on the **Average (Mean)** across all benchmark score columns shown in the table."
        ),
        "methodology_title": "Irish LLM Benchmark Methodology",
        "methodology_body": f"""
This leaderboard benchmarks large language models on Irish-focused tasks. Irish, a language classified by UNESCO as definitely endangered, risks being left behind in the era of Generative AI due to the scarcity of linguistic resources. This leaderboard aims to assess and track LLM performance on the language across several dimensions.

### Benchmarks

**IRLBench**  
Sourced from the 2024 Irish Leaving Certificate. The dataset spans 12 representative subjects and evaluates long-form generation and reasoning capabilities, providing a comprehensive assessment of both answer correctness and language fidelity.

**IrishQA**  
A multiple choice question-answering dataset on topics surrounding Ireland and its cultural nuances. The dataset has a total of 400 question-answer pairs. Each pair is accompanied by a paragraph containing the contextual information necessary to answer the question.

**Irish-BLiMP**  
A dataset of 1,020 minimal sentence pairs spanning a taxonomy of 11 linguistic features and 102 paradigms.

**Silicon in Irish**  
Suite of 1,341 tests across 25 grammatical features - everything from basic noun pluralisation to complex verb forms, and all in-between.

**IrishMultiJail (TBU)**  
Planned benchmark focusing on multilingual safety and jailbreak robustness for Irish / Irish-context prompts.

**Irish GDPval (TBU)**  
Planned benchmark focusing on Irish language and Ireland-relevant capabilities aligned with GDPval-style evaluation.

### Aggregation

Scores across the benchmarks are aggregated into an overall ranking **Average**.
""",
        "submit_title": "Submit",
        "submit_body": f"""
If you would like to submit a model, report an issue, or contact the research team, please email:

**[{CONTACT_EMAIL}](mailto:{CONTACT_EMAIL})**

""",
        "total_models": "Total Models",
        "open_models": "Open Models",
        "updated": "Last updated",
        "source": "Source",
        "warning": "Warning",
        "source_value": "Google Sheets (live)",
        "attribution": "Logos shown for attribution and partnership acknowledgement.",
        "no_data": "No data available.",
    },
    "Gaeilge": {
        "title": "Clár Ceannais LLM na Gaeilge",
        "subtitle": "Ag meastóireacht ar múnlaí móra teanga le tagarmharcanna atá dírithe ar an nGaeilge.",
        "leaderboard_tab": "🏅 Clár Ceannais",
        "methodology_tab": "📘 Modh Oibre",
        "submit_tab": "📌 Aighnigh",
        "search_label": "Cuardaigh",
        "search_placeholder": "Cuardaigh samhail, tagarmharc, srl.",
        "license_label": "Ceadúnas",
        "sort_label": "Sórtáil de réir",
        "order_label": "Treo sórtála",
        "language_label": "Language / Teanga",
        "refresh_label": "Athnuaigh de láimh",
        "rank_explanation": (
            "Tá an **Rang** bunaithe ar an scór **Average (Meán)** trasna na gcolún scórála go léir a thaispeántar sa tábla."
        ),
        "methodology_title": "Modheolaíocht Thagarmharcanna LLM na Gaeilge",
        "methodology_body": f"""
This leaderboard benchmarks large language models on Irish-focused tasks. Irish, a language classified by UNESCO as definitely endangered, risks being left behind in the era of Generative AI due to the scarcity of linguistic resources. This leaderboard aims to assess and track LLM performance on the language across several dimensions.

### Benchmarks

**IRLBench**  
Sourced from the 2024 Irish Leaving Certificate. The dataset spans 12 representative subjects and evaluates long-form generation and reasoning capabilities, providing a comprehensive assessment of both answer correctness and language fidelity.

**IrishQA**  
A multiple choice question-answering dataset on topics surrounding Ireland and its cultural nuances. The dataset has a total of 400 question-answer pairs. Each pair is accompanied by a paragraph containing the contextual information necessary to answer the question.

**Irish-BLiMP**  
A dataset of 1,020 minimal sentence pairs spanning a taxonomy of 11 linguistic features and 102 paradigms.

**Silicon in Irish**  
Sraith de 1,341 tástáil thar 25 gné ghramadaí — gach rud ó iolrú bunúsach ainmfhocal go foirmeacha casta briathra, agus gach rud idir eatarthu.

**IrishMultiJail (TBU)**  
Planned benchmark focusing on multilingual safety and jailbreak robustness for Irish / Irish-context prompts.

**Irish GDPval (TBU)**  
Planned benchmark focusing on Irish language and Ireland-relevant capabilities aligned with GDPval-style evaluation.

### Aggregation

Scores across the benchmarks are aggregated into an overall ranking **Average**.
""",
        "submit_title": "Aignigh",
        "submit_body": f"""
Chun samhail a aighniú, nó fadhb a thuairisciú, nó teagmháil a dhéanamh leis an bhfoireann taighde, seol ríomhphost le do thoil chuig:

**[{CONTACT_EMAIL}](mailto:{CONTACT_EMAIL})**

""",
        "total_models": "Líon Samhlacha",
        "open_models": "Samhlacha Oscailte",
        "updated": "Nuashonraithe",
        "source": "Foinse",
        "warning": "Rabhadh",
        "source_value": "Google Sheets (beo)",
        "attribution": "Taispeántar na lógónna mar admháil ar chomhpháirtíocht agus ar thacaíocht.",
        "no_data": "Níl sonraí ar fáil.",
    },
}

GAEILGE_TABLE_HEADERS = {
    "rank": "Ranga",
    "model": "Samhail",
    "model name": "Samhail",
    "license": "Ceadúnas",
    "licence": "Ceadúnas",
    "average": "Meán",
    "cost (electricity)": "Costas (leictreachas)",
    "cost (price)": "Costas (praghas)",
}

GAEILGE_LICENSE_VALUES = {
    "open": "Oscailte",
    "proprietary": "Dílseánaigh",
}

# =========================
# HELPERS
# =========================
def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

def str_rm_newlines(s):
    return str(s).replace("\n", " ").replace("\r", " ").strip()

def normalize_language(value):
    if value is None:
        return DEFAULT_LANGUAGE

    normalized = str(value).strip().lower()
    if normalized in {"irish", "ga", "gaeilge"}:
        return "Gaeilge"
    if normalized in {"english", "en"}:
        return "English"
    return DEFAULT_LANGUAGE


def language_from_request(request: gr.Request | None):
    if request is None:
        return DEFAULT_LANGUAGE

    query_params = getattr(request, "query_params", {}) or {}
    return normalize_language(query_params.get("lang"))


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


def get_license_col(df: pd.DataFrame):
    for c in ["License", "Licence"]:
        if c in df.columns:
            return c
    return None


def fetch_data(force=False):
    global _cache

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
    if language != "Gaeilge":
        return str(col)
    return GAEILGE_TABLE_HEADERS.get(str(col).strip().lower(), str(col))


def display_license_value(value, language):
    formatted = format_cell(value)
    if language != "Gaeilge":
        return formatted
    return GAEILGE_LICENSE_VALUES.get(formatted.strip().lower(), formatted)


def get_display_license_choices(license_choices, language):
    if language != "Gaeilge":
        return license_choices
    return [
        ALL_SENTINEL if choice == ALL_SENTINEL else display_license_value(choice, language)
        for choice in license_choices
    ]


def license_filter_to_raw(value, license_choices):
    if value in [None, "", ALL_SENTINEL]:
        return ALL_SENTINEL

    value_text = str(value).strip()
    for choice in license_choices:
        if str(choice).strip().lower() == value_text.lower():
            return choice

    reverse_translations = {
        translated.strip().lower(): raw
        for raw, translated in GAEILGE_LICENSE_VALUES.items()
    }
    raw_lookup = reverse_translations.get(value_text.lower())
    if raw_lookup is None:
        return ALL_SENTINEL

    for choice in license_choices:
        if str(choice).strip().lower() == raw_lookup:
            return choice
    return ALL_SENTINEL


def get_display_sort_choices(sort_choices, language):
    if language != "Gaeilge":
        return sort_choices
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


def render_table_html(df, language):
    t = TEXTS[language]

    if df.empty:
        return f"""
        <div class="table-wrap">
            <div class="empty-state">{escape(t["no_data"])}</div>
        </div>
        """

    header_html = "".join(f"<th>{escape(display_table_header(col, language))}</th>" for col in df.columns)
    license_col = get_license_col(df)

    rows = []
    for _, row in df.iterrows():
        tds = []
        for col in df.columns:
            cell_value = row[col]
            if license_col == col:
                cell_text = display_license_value(cell_value, language)
            else:
                cell_text = format_cell(cell_value)
            tds.append(f"<td>{escape(cell_text)}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")

    return f"""
    <div class="table-wrap">
        <table class="leaderboard-table">
            <thead>
                <tr>{header_html}</tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
    </div>
    """


def render_header_html(language):
    t = TEXTS[language]
    return f"""
    <div class="hero-copy">
        <div class="hero-title">{escape(t["title"])}</div>
        <div class="hero-subtitle">{escape(t["subtitle"])}</div>
    </div>
    """


def render_stats_html(language, df, updated):
    t = TEXTS[language]
    license_col = get_license_col(df)
    open_count = 0
    if license_col:
        open_count = df[license_col].astype(str).str.contains("open", case=False, na=False).sum()

    return f"""
    <div class="stats-grid">
        <div><strong>{t["total_models"]}:</strong> {len(df)}</div>
        <div><strong>{t["open_models"]}:</strong> {open_count}</div>
        <div><strong>{t["updated"]}:</strong> {escape(str(updated))}</div>
        <div><strong>{t["source"]}:</strong> {escape(t["source_value"])}</div>
    </div>
    """


def render_logos_html(language):
    t = TEXTS[language]
    return f"""
    <div class="logos-wrap">
        <img src="{LOGO_UDARAS}" alt="Údarás na Gaeltachta" onerror="this.style.display='none'">
        <img src="{LOGO_UCC}" alt="UCC" onerror="this.style.display='none'">
        <img src="{LOGO_UL}" alt="University of Limerick" onerror="this.style.display='none'">
    </div>
    <div class="logos-caption">{escape(t["attribution"])}</div>
    """


def refresh_all(language, search, license_filter, sort_by, sort_dir, force_refresh=False):
    safe_language = normalize_language(language)
    t = TEXTS[safe_language]
    df, updated, error = fetch_data(force=force_refresh)

    license_choices = get_license_choices(df)
    display_license_choices = get_display_license_choices(license_choices, safe_language)
    sort_choices = get_sort_choices(df)
    display_sort_choices = get_display_sort_choices(sort_choices, safe_language)

    safe_search = search if search is not None else ""
    safe_license = license_filter_to_raw(license_filter, license_choices)
    safe_display_license = (
        ALL_SENTINEL
        if safe_license == ALL_SENTINEL
        else display_license_value(safe_license, safe_language)
    )
    safe_sort = sort_choice_to_raw(sort_by, sort_choices)
    safe_dir = sort_dir if sort_dir in ["Ascending", "Descending"] else DEFAULT_DIRECTION

    filtered = apply_filters(df, safe_search, safe_license, safe_sort, safe_dir)
    warning_md = f"⚠️ **{t['warning']}:** {error}" if error else ""

    return (
        render_header_html(safe_language),
        render_stats_html(safe_language, filtered, updated),
        warning_md,
        render_table_html(filtered, safe_language),
        t["rank_explanation"],
        "## " + t["methodology_title"],
        t["methodology_body"],
        "## " + t["submit_title"],
        t["submit_body"],
        render_logos_html(safe_language),
        gr.update(label=t["language_label"], choices=list(TEXTS.keys()), value=safe_language),
        gr.update(label=t["search_label"], placeholder=t["search_placeholder"], value=safe_search),
        gr.update(label=t["license_label"], choices=display_license_choices, value=safe_display_license),
        gr.update(label=t["sort_label"], choices=display_sort_choices, value=safe_sort),
        gr.update(label=None, choices=["Ascending", "Descending"], value=safe_dir),
        gr.update(value=t["refresh_label"]),
        gr.Tab(label=t["leaderboard_tab"]),
        gr.Tab(label=t["methodology_tab"]),
        gr.Tab(label=t["submit_tab"]),
    )


# =========================
# INITIAL DATA
# =========================
df_init, updated_init, error_init = fetch_data(force=True)
license_choices_init = get_license_choices(df_init)
sort_choices_init = get_sort_choices(df_init)

# =========================
# CSS
# =========================
CUSTOM_CSS = """
footer { display: none !important; }

:root {
    color-scheme: light !important;
    --body-background-fill: #ffffff !important;
    --body-background-fill-subdued: #fbfdfb !important;
    --background-fill-primary: #ffffff !important;
    --background-fill-secondary: #ffffff !important;
    --block-background-fill: #ffffff !important;
    --block-border-color: #d9e7dd !important;
    --input-background-fill: #ffffff !important;
    --input-border-color: #cfe1d4 !important;
    --button-primary-background-fill: #169b62 !important;
    --button-primary-background-fill-hover: #128451 !important;
    --button-primary-text-color: #ffffff !important;
    --button-secondary-background-fill: #eff8f2 !important;
    --button-secondary-background-fill-hover: #e4f4e9 !important;
    --button-secondary-text-color: #14532d !important;
    --button-secondary-border-color: #b8d9c1 !important;
}

html,
body,
.gradio-container,
.app,
.main,
form {
    background: #ffffff !important;
    color: #111827 !important;
    margin: 0 !important;
    box-shadow: none !important;
}

.gradio-container * {
    box-shadow: none !important;
}

.gradio-container,
.gradio-container div,
.gradio-container section,
.gradio-container article,
.gradio-container aside,
.gradio-container fieldset,
.gradio-container .gr-block,
.gradio-container .gr-box,
.gradio-container .gr-panel,
.gradio-container .gr-group,
.gradio-container .gr-form,
.gradio-container .gr-column,
.gradio-container .gr-row,
.gradio-container .wrap,
.gradio-container .container,
.gradio-container [data-testid],
.gradio-container [role="radiogroup"] {
    background: #ffffff !important;
    color: #111827 !important;
}

.table-card,
.table-card > div,
.table-card > div > div,
.table-card .gr-block,
.table-card .gr-box,
.table-card .gr-panel,
.table-card .gr-group,
.table-card .gr-form,
.table-card .gr-column,
.table-card .gr-row,
.table-card .wrap,
.table-card .container,
.table-card [data-testid],
.table-card fieldset,
.table-card label,
.table-card span {
    background: #ffffff !important;
    color: #111827 !important;
    background-image: none !important;
}

.main-shell {
    max-width: 1140px !important;
    margin: 0 auto !important;
    padding: 10px 16px 28px 16px !important;
    background: #ffffff !important;
}

.hero {
    background: #ffffff !important;
    border: 1px solid #d9e7dd !important;
    border-radius: 14px !important;
    padding: 18px 18px 14px 18px !important;
    margin-bottom: 16px !important;
}

.hero-top {
    align-items: flex-start !important;
    gap: 12px !important;
    margin-bottom: 0 !important;
}

.hero-copy {
    min-width: 0 !important;
}

.hero-title {
    font-size: 20px !important;
    font-weight: 800 !important;
    color: #14532d !important;
    margin-bottom: 8px !important;
}

.hero-subtitle {
    font-size: 13px !important;
    color: #4b5563 !important;
    margin-bottom: 0 !important;
}

.language-control-shell {
    flex: 0 0 175px !important;
    max-width: 175px !important;
    margin-left: auto !important;
}

.language-control-shell label,
.language-control-shell .block-label {
    display: none !important;
}

.language-control {
    width: 100% !important;
}

.content-shell {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
    margin: 0 !important;
}

.table-card,
.light-card {
    background: #ffffff !important;
    border: 1px solid #d9e7dd !important;
    border-radius: 10px !important;
    padding: 12px !important;
}

.table-card {
    min-height: 100% !important;
}

.filter-toolbar {
    align-items: flex-end !important;
    gap: 10px !important;
    margin-bottom: 12px !important;
    padding-bottom: 12px !important;
    border-bottom: 1px solid #d9e7dd !important;
}

.filter-toolbar .gr-form {
    gap: 10px !important;
}

.refresh-control {
    align-self: flex-end !important;
}

.refresh-control button {
    min-height: 42px !important;
    width: 100% !important;
}

.tab-nav {
    margin-bottom: 12px !important;
    border-bottom: 1px solid #d9e7dd !important;
    background: #ffffff !important;
}

.tab-nav button {
    background: #ffffff !important;
    border: none !important;
    padding: 8px 12px !important;
    margin-right: 6px !important;
}

.tab-nav button span {
    color: #4b5563 !important;
    font-weight: 600 !important;
    font-size: 14px !important;
}

.tab-nav button.selected {
    background: #ffffff !important;
    border: 1px solid #d9e7dd !important;
    border-bottom: 1px solid #ffffff !important;
    border-radius: 8px 8px 0 0 !important;
    position: relative !important;
}

.tab-nav button.selected::after {
    content: "" !important;
    position: absolute !important;
    left: 10px !important;
    right: 10px !important;
    bottom: -1px !important;
    height: 3px !important;
    border-radius: 999px !important;
    background: linear-gradient(90deg, #169b62 0%, #ff883e 100%) !important;
}

.tab-nav button.selected span {
    color: #14532d !important;
}

label,
.block-label {
    color: #14532d !important;
    font-weight: 600 !important;
    font-size: 14px !important;
}

input,
textarea,
select,
option {
    background: #ffffff !important;
    color: #111827 !important;
    border: 1px solid #cfe1d4 !important;
    border-radius: 8px !important;
}

textarea::placeholder,
input::placeholder {
    color: #9ca3af !important;
    opacity: 1 !important;
}

textarea:focus,
input:focus,
select:focus {
    border-color: #169b62 !important;
    box-shadow: 0 0 0 2px rgba(22, 155, 98, 0.10) !important;
}

[data-testid="dropdown"],
[data-testid="dropdown"] *,
[data-testid="dropdown"] span,
[data-testid="dropdown"] input,
[data-testid="dropdown"] button {
    background: #ffffff !important;
    color: #111827 !important;
    border-color: #cfe1d4 !important;
    background-image: none !important;
}

fieldset,
[role="radiogroup"] {
    background: #ffffff !important;
    border: none !important;
    gap: 10px !important;
}

fieldset label {
    background: #ffffff !important;
    border: 1px solid #cfe1d4 !important;
    border-radius: 999px !important;
    padding: 6px 12px !important;
    color: #14532d !important;
}

input[type="radio"] {
    appearance: auto !important;
    -webkit-appearance: radio !important;
    accent-color: #169b62 !important;
    border-radius: 50% !important;
}

fieldset label:hover {
    background: #f5fbf7 !important;
}

fieldset label:has(input:checked),
fieldset label:has(input:checked) span {
    background: #ffffff !important;
    border-color: #cfe1d4 !important;
    color: #14532d !important;
}

button,
.gr-button {
    border-radius: 8px !important;
    font-weight: 700 !important;
}

button.secondary,
.gr-button-secondary,
button[variant="secondary"] {
    background: linear-gradient(180deg, #eff8f2 0%, #e4f4e9 100%) !important;
    color: #14532d !important;
    border: 1px solid #b8d9c1 !important;
}

button.secondary:hover,
.gr-button-secondary:hover,
button[variant="secondary"]:hover {
    background: linear-gradient(180deg, #e4f4e9 0%, #d9efdf 100%) !important;
}

button.primary,
.gr-button-primary {
    background: #169b62 !important;
    color: #ffffff !important;
    border: 1px solid #128451 !important;
}

button.primary:hover,
.gr-button-primary:hover {
    background: #128451 !important;
}

.stats-grid {
    display: grid !important;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)) !important;
    gap: 6px 14px !important;
    margin-bottom: 10px !important;
    font-size: 13px !important;
    line-height: 1.45 !important;
    color: #111827 !important;
    background: #ffffff !important;
}

.stats-grid strong {
    color: #14532d !important;
}

.table-wrap {
    width: 100% !important;
    max-height: 430px !important;
    overflow-x: auto !important;
    overflow-y: auto !important;
    border: 1px solid #d9e7dd !important;
    border-radius: 8px !important;
    background: #ffffff !important;
}

.leaderboard-table {
    width: 100% !important;
    border-collapse: collapse !important;
    background: #ffffff !important;
    font-size: 13px !important;
}

.leaderboard-table thead,
.leaderboard-table thead tr,
.leaderboard-table thead th {
    background: linear-gradient(180deg, #f7fcf8 0%, #eef8f1 100%) !important;
    color: #14532d !important;
}

.leaderboard-table thead th {
    position: sticky !important;
    top: 0 !important;
    border-bottom: 1px solid #d9e7dd !important;
    padding: 10px 10px !important;
    text-align: left !important;
    white-space: nowrap !important;
    z-index: 2 !important;
    font-weight: 700 !important;
}

.leaderboard-table td {
    background: #ffffff !important;
    color: #111827 !important;
    padding: 10px 10px !important;
    border-bottom: 1px solid #eef4ef !important;
    white-space: nowrap !important;
    vertical-align: top !important;
}

.leaderboard-table tbody tr:nth-child(even) td {
    background: #fcfefd !important;
}

.leaderboard-table tbody tr:hover td {
    background: #f4fbf6 !important;
}

.notice-text,
.notice-text *,
.markdown,
.markdown *,
.prose,
.prose *,
.gr-markdown,
.gr-markdown * {
    color: #111827 !important;
    background: #ffffff !important;
}

.notice-text strong,
.markdown strong,
.prose strong {
    color: #14532d !important;
}

.empty-state {
    padding: 20px !important;
    color: #6b7280 !important;
    background: #ffffff !important;
}

.logos-wrap {
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    gap: 36px !important;
    flex-wrap: wrap !important;
    margin-top: 18px !important;
    background: #ffffff !important;
}

.logos-wrap img {
    max-height: 42px !important;
    width: auto !important;
    object-fit: contain !important;
    background: transparent !important;
}

.logos-caption {
    text-align: center !important;
    font-size: 12px !important;
    color: #6b7280 !important;
    margin-top: 8px !important;
    background: #ffffff !important;
}

#warning-box {
    margin-bottom: 8px !important;
}

@media (max-width: 900px) {
    .filter-toolbar {
        align-items: stretch !important;
    }

    .language-control-shell {
        flex: 1 1 100% !important;
        min-width: 100% !important;
        max-width: 100% !important;
        margin-left: 0 !important;
    }
}
"""

# =========================
# UI
# =========================
with gr.Blocks(theme=gr.themes.Default(), css=CUSTOM_CSS) as demo:
    with gr.Column(elem_classes=["main-shell"]):
        with gr.Group(elem_classes=["hero"]):
            with gr.Row(equal_height=False, elem_classes=["hero-top"]):
                with gr.Column(scale=1, min_width=320):
                    header_html = gr.HTML(render_header_html(DEFAULT_LANGUAGE))
                with gr.Column(scale=0, min_width=175, elem_classes=["language-control-shell"]):
                    language_dropdown = gr.Dropdown(
                        choices=list(TEXTS.keys()),
                        value=DEFAULT_LANGUAGE,
                        label=TEXTS["English"]["language_label"],
                        allow_custom_value=False,
                        filterable=False,
                        interactive=True,
                        elem_classes=["language-control"],
                    )

        with gr.Tabs():
            with gr.Tab(TEXTS["English"]["leaderboard_tab"]) as leaderboard_tab:
                with gr.Group(elem_classes=["content-shell"]):
                    with gr.Group(elem_classes=["table-card"]):
                        with gr.Row(equal_height=False, elem_classes=["filter-toolbar"]):
                            with gr.Column(scale=3, min_width=240):
                                search = gr.Textbox(
                                    label=TEXTS["English"]["search_label"],
                                    placeholder=TEXTS["English"]["search_placeholder"],
                                    value="",
                                    lines=1
                                )

                            with gr.Column(scale=1, min_width=150):
                                license_filter = gr.Dropdown(
                                    choices=license_choices_init,
                                    value=ALL_SENTINEL,
                                    label=TEXTS["English"]["license_label"],
                                    allow_custom_value=False,
                                    interactive=True
                                )

                            with gr.Column(scale=1, min_width=150):
                                sort_by = gr.Dropdown(
                                    choices=sort_choices_init,
                                    value=DEFAULT_SORT,
                                    label=TEXTS["English"]["sort_label"],
                                    allow_custom_value=False,
                                    interactive=True
                                )

                            with gr.Column(scale=1, min_width=190):
                                sort_dir = gr.Radio(
                                    choices=["Ascending", "Descending"],
                                    value=DEFAULT_DIRECTION,
                                    label=""
                                )

                            with gr.Column(scale=0, min_width=150, elem_classes=["refresh-control"]):
                                refresh_btn = gr.Button(TEXTS["English"]["refresh_label"], variant="secondary")

                        stats_html = gr.HTML(render_stats_html(DEFAULT_LANGUAGE, df_init, updated_init))
                        warning_md = gr.Markdown(
                            "" if not error_init else f"⚠️ **Warning:** {error_init}",
                            elem_id="warning-box"
                        )
                        table_html = gr.HTML(render_table_html(df_init, DEFAULT_LANGUAGE))
                        rank_md = gr.Markdown(TEXTS["English"]["rank_explanation"], elem_classes=["notice-text"])

            with gr.Tab(TEXTS["English"]["methodology_tab"]) as methodology_tab:
                with gr.Group(elem_classes=["light-card"]):
                    methodology_title = gr.Markdown("## " + TEXTS["English"]["methodology_title"])
                    methodology_body = gr.Markdown(TEXTS["English"]["methodology_body"])

            with gr.Tab(TEXTS["English"]["submit_tab"]) as submit_tab:
                with gr.Group(elem_classes=["light-card"]):
                    submit_title = gr.Markdown("## " + TEXTS["English"]["submit_title"])
                    submit_body = gr.Markdown(TEXTS["English"]["submit_body"])

        logos_html = gr.HTML(render_logos_html(DEFAULT_LANGUAGE))

    inputs = [language_dropdown, search, license_filter, sort_by, sort_dir]
    outputs = [
        header_html,
        stats_html,
        warning_md,
        table_html,
        rank_md,
        methodology_title,
        methodology_body,
        submit_title,
        submit_body,
        logos_html,
        language_dropdown,
        search,
        license_filter,
        sort_by,
        sort_dir,
        refresh_btn,
        leaderboard_tab,
        methodology_tab,
        submit_tab,
    ]

    def update_ui(language_val, search_val, license_val, sort_by_val, sort_dir_val, force=False):
        return refresh_all(
            language_val,
            search_val,
            license_val,
            sort_by_val,
            sort_dir_val,
            force_refresh=force
        )

    sync_language_url_js = """
    (language, search, licenseFilter, sortBy, sortDir) => {
        const url = new URL(window.location.href);
        const normalized = String(language || "").trim().toLowerCase();
        const langParam = normalized === "gaeilge" ? "gaeilge" : "english";
        url.searchParams.set("lang", langParam);
        window.history.replaceState(null, "", url);
        return [language, search, licenseFilter, sortBy, sortDir];
    }
    """

    canonicalize_language_url_js = """
    (search, licenseFilter, sortBy, sortDir) => {
        const url = new URL(window.location.href);
        const current = String(url.searchParams.get("lang") || "").trim().toLowerCase();
        if (["irish", "ga", "gaeilge"].includes(current)) {
            url.searchParams.set("lang", "gaeilge");
            window.history.replaceState(null, "", url);
        } else if (["english", "en"].includes(current)) {
            url.searchParams.set("lang", "english");
            window.history.replaceState(null, "", url);
        }
        return [search, licenseFilter, sortBy, sortDir];
    }
    """

    language_dropdown.change(fn=update_ui, inputs=inputs, outputs=outputs, js=sync_language_url_js)

    for comp in [search, license_filter, sort_by, sort_dir]:
        comp.change(fn=update_ui, inputs=inputs, outputs=outputs)

    refresh_btn.click(
        fn=lambda a, b, c, d, e: update_ui(a, b, c, d, e, True),
        inputs=inputs,
        outputs=outputs
    )

    def load_from_url(search_val, license_val, sort_by_val, sort_dir_val, request: gr.Request):
        return refresh_all(
            language_from_request(request),
            search_val,
            license_val,
            sort_by_val,
            sort_dir_val,
        )

    demo.load(
        fn=load_from_url,
        inputs=[search, license_filter, sort_by, sort_dir],
        outputs=outputs,
        js=canonicalize_language_url_js,
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
