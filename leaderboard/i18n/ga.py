from leaderboard.config import CONTACT_EMAIL


TEXT = {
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
}

TABLE_HEADERS = {
    "rank": "Ranga",
    "model": "Samhail",
    "model name": "Samhail",
    "license": "Ceadúnas",
    "licence": "Ceadúnas",
    "average": "Meán",
    "cost (electricity)": "Costas (leictreachas)",
    "cost (price)": "Costas (praghas)",
}

LICENSE_VALUES = {
    "open": "Oscailte",
    "proprietary": "Dílseánaigh",
}
