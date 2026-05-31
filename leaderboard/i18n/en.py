from leaderboard.config import CONTACT_EMAIL


TEXT = {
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
    "methodology_body": """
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
    "source_value": "live",
    "attribution": "Logos shown for attribution and partnership acknowledgement.",
    "no_data": "No data available.",
    "all_label": "All",
    "sort_directions": {
        "Ascending": "Ascending",
        "Descending": "Descending",
    },
    "logo_links": {
        "udaras": "https://udaras.ie/en/",
        "ucc": "https://www.ucc.ie/",
        "ul": "https://www.ul.ie/",
    },
}

TABLE_HEADERS = {}
LICENSE_VALUES = {}
