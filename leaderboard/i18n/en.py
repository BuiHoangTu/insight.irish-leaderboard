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
    "show_metadata_label": "Show model attributes",
    "rank_explanation": (
        "**Rank** is based on the **Weighted Average**, a saturation-adjusted score across benchmark columns."
    ),
    "methodology_title": "Irish LLM Benchmark Methodology",
    "methodology_body": """
This leaderboard benchmarks large language models on Irish-focused tasks. Irish, a language classified by UNESCO as definitely endangered, risks being left behind in the era of Generative AI due to the scarcity of linguistic resources. This leaderboard aims to assess and track LLM performance on the language across several dimensions.

### Benchmarks

**IRLBench**  
Sourced from the 2024 Irish Leaving Certificate. The dataset spans 12 representative subjects and evaluates long-form generation and reasoning capabilities, providing a comprehensive assessment of both answer correctness and language fidelity [[1]](#ref-irlbench).

**IrishQA**  
A multiple choice question-answering dataset on topics surrounding Ireland and its cultural nuances. The dataset has a total of 400 question-answer pairs. Each pair is accompanied by a paragraph containing the contextual information necessary to answer the question [[4]](#ref-uccix).

**Irish-BLiMP**  
A dataset of 1,020 minimal sentence pairs spanning a taxonomy of 11 linguistic features and 102 paradigms [[2]](#ref-irish-blimp).

**Silicon in Irish**  
Suite of 1,341 tests across 25 grammatical features - everything from basic noun pluralisation to complex verb forms, and all in-between [[3]](#ref-silicon-in-irish).

**IrishMultiJail (TBU)**  
Planned benchmark focusing on multilingual safety and jailbreak robustness for Irish / Irish-context prompts.

**Irish GDPval (TBU)**  
Planned benchmark focusing on Irish language and Ireland-relevant capabilities aligned with GDPval-style evaluation.

### Aggregation

Scores across the benchmarks are aggregated into a **Weighted Average**. Each benchmark is min-max normalized, then weighted by its interquartile range and remaining headroom, using `IQR(normalized scores) * (1 - median(normalized scores))`. The displayed Weighted Average ignores missing benchmark results and renormalizes available weights per model; ranking uses the same weighted method with missing normalized scores treated as `0`.

### References

<a id="ref-irlbench"></a>[1] Khanh-Tung Tran, Duc-Hai Nguyen, Barry O'Sullivan, and Hoang D. Nguyen. 2026. IRLBench: A Multi-modal, Culturally Grounded, Parallel Irish-English Benchmark for Open-Ended LLM Reasoning Evaluation. In Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1 (KDD '26). Association for Computing Machinery, New York, NY, USA, 2794–2805. https://doi.org/10.48550/arXiv.2505.13498

<a id="ref-irish-blimp"></a>[2] McGiff, J., Tran, K.-T., Mulcahy, W., Luinín, D. Ó., Dalzell, J., Bhroin, R. N., Burke, A., O'Sullivan, B., Nguyen, H. D., & Nikolov, N. S. (2025). Irish-BLiMP: A Linguistic Benchmark for Evaluating Human and Language Model Performance in a Low-Resource Setting (arXiv:2510.20957). arXiv. https://doi.org/10.48550/arXiv.2510.20957

<a id="ref-silicon-in-irish"></a>[3] Caidéiseach. (2025, May 22). Silicon in Irish (Part 2) [Substack newsletter]. Caideiseach's Substack. https://caideiseach.substack.com/p/irish-in-silicon-part-2

<a id="ref-uccix"></a>[4] Tran, K.-T., O'Sullivan, B., & Nguyen, H. D. (2024). UCCIX: Irish-eXcellence Large Language Model. In U. Endriss, F. S. Melo, K. Bach, A. Bugarín-Diz, J. M. Alonso-Moral, S. Barro, & F. Heintz (Eds.), Frontiers in Artificial Intelligence and Applications. IOS Press. https://doi.org/10.3233/FAIA241040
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

TABLE_HEADERS = {
    "weighted average": "Weighted Average",
}
LICENSE_VALUES = {}
