from leaderboard.config import CONTACT_EMAIL


TEXT = {
    "title": "Clár Ceannais LLM na Gaeilge",
    "subtitle": "Ag déanamh meastóireacht ar mhúnlaí móra teanga (LLManna) le tagarmharcanna atá dírithe ar an nGaeilge.",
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
    "show_metadata_label": "Taispeáin tréithe samhla",
    "rank_explanation": (
        "Tá an **Rang** bunaithe ar an **Meán Ualaithe**, scór coigeartaithe de réir sáithithe thar na tagarmharcanna."
    ),
    "methodology_title": "ModhOibre Chlár Ceannais LLM na Gaeilge",
    "methodology_body": """
Déanann an clár ceannais seo tagarmharcáil ar shamhlacha móra teanga (LLManna) i dtascanna a dhíríonn ar an nGaeilge. Tá an Ghaeilge, atá aicmithe ag UNESCO mar theanga atá cinnte i mbaol, i gcontúirt bheith fágaithe ar gcúl i ré na hIntleachta Saorga Gineadaí de bharr ghanntanas na n-acmhainní teangeolaíocha. Tá sé mar aidhm ag an gclár ceannais seo feidhmíocht na LLManna sa teanga a mheas agus a rianú thar mórán gnéithe.

### Tagarmharcanna

**IRLBench**  
Faighte ó Ardteistiméireacht na hÉireann 2024. Clúdaíonn an tacar sonraí 12 ábhar ionadaíocha agus déanann sé measúnú ar chumas giniúna fadfhoirme agus ar chumas réasúnaíochta, agus tugann sé measúnú cuimsitheach araon ar chruinneas na bhfreagraí agus ar dhílseacht teanga [[1]](#ref-irlbench).

**IrishQA**  
Tacar sonraí freagartha ceisteanna ilrogha ar thopaicí a bhaineann le hÉirinn agus lena saintréithe cultúrtha — le 400 péire ceist-fhreagra san iomlán. Gabhann alt le gach péire ina bhfuil an t-eolas comhthéacsach is gá chun an cheist a fhreagairt [[4]](#ref-uccix).

**Irish-BLiMP**  
Tacar sonraí ina bhfuil 1,020 péire íosta abairtí, ag clúdach tacsanomaíochta de 11 ghné theangeolaíoch agus 102 paraidím [[2]](#ref-irish-blimp).

**Silicon in Irish**  
Sraith de 1,341 tástáil thar 25 gné ghramadaí — gach rud ó iolrú bunúsach ainmfhocal go foirmeacha casta briathra, agus gach rud idir eatarthu [[3]](#ref-silicon-in-irish).

**IrishMultiJail (TBU)**  
Tagarmharc beartaithe a dhíreoidh ar shábháilteacht ilteangach agus ar dhúshlántacht in aghaidh briseadh príosúin (jailbreak) i gcás leideanna i nGaeilge nó i gcomhthéacs Éireannach.

**Irish GDPval (TBU)**  
Tagarmharc beartaithe a dhíreoidh ar an nGaeilge agus ar chumais a bhaineann le hÉirinn, de chineál GDPval.

### Comhiomlánú

Comhiomlánaítear na scóir ó na tagarmharcanna ina **Meán Ualaithe**. Déantar gach tagarmharc a normalú le min-max, agus ansin cuirtear ualach air de réir a raoin idircheathairíligh agus an spáis atá fágtha ag an mbarr: `IQR(scóir normalaithe) * (1 - airmheán(scóir normalaithe))`. Sa Mheán Ualaithe a thaispeántar, fágtar torthaí tagarmhairc atá in easnamh ar lár agus athnormalúitear na hualaí atá ar fáil don tsamhail; sa rangú, úsáidtear an modh ualaithe céanna agus caitear le scóir normalaithe atá in easnamh mar `0`.

### Tagairtí

<a id="ref-irlbench"></a>[1] Khanh-Tung Tran, Duc-Hai Nguyen, Barry O'Sullivan, and Hoang D. Nguyen. 2026. IRLBench: A Multi-modal, Culturally Grounded, Parallel Irish-English Benchmark for Open-Ended LLM Reasoning Evaluation. In Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1 (KDD '26). Association for Computing Machinery, New York, NY, USA, 2794–2805. https://doi.org/10.48550/arXiv.2505.13498

<a id="ref-irish-blimp"></a>[2] McGiff, J., Tran, K.-T., Mulcahy, W., Luinín, D. Ó., Dalzell, J., Bhroin, R. N., Burke, A., O'Sullivan, B., Nguyen, H. D., & Nikolov, N. S. (2025). Irish-BLiMP: A Linguistic Benchmark for Evaluating Human and Language Model Performance in a Low-Resource Setting (arXiv:2510.20957). arXiv. https://doi.org/10.48550/arXiv.2510.20957

<a id="ref-silicon-in-irish"></a>[3] Caidéiseach. (2025, May 22). Silicon in Irish (Part 2) [Substack newsletter]. Caideiseach's Substack. https://caideiseach.substack.com/p/irish-in-silicon-part-2

<a id="ref-uccix"></a>[4] Tran, K.-T., O'Sullivan, B., & Nguyen, H. D. (2024). UCCIX: Irish-eXcellence Large Language Model. In U. Endriss, F. S. Melo, K. Bach, A. Bugarín-Diz, J. M. Alonso-Moral, S. Barro, & F. Heintz (Eds.), Frontiers in Artificial Intelligence and Applications. IOS Press. https://doi.org/10.3233/FAIA241040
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
    "source_value": "beo",
    "attribution": "Taispeántar na lógónna mar admháil ar chomhpháirtíocht agus ar thacaíocht.",
    "no_data": "Níl sonraí ar fáil.",
    "all_label": "Uile",
    "sort_directions": {
        "Ascending": "Ardaitheach",
        "Descending": "Íslitheach",
    },
    "logo_links": {
        "udaras": "https://udaras.ie/",
        "ucc": "https://www.ucc.ie/",
        "ul": "https://www.ul.ie/",
    },
}

TABLE_HEADERS = {
    "rank": "Ranga",
    "model": "Samhail",
    "model name": "Samhail",
    "license": "Ceadúnas",
    "licence": "Ceadúnas",
    "weighted average": "Meán Ualaithe",
    "average": "Meán",
    "release date": "Dáta Seolta",
    "context window": "Raon",
    "cost (input $/m)": "Costas (Ionchur $/M)",
    "cost (output $/m)": "Costas (Aschur $/M)",
    "model size": "Méid Samhla",
    "active param": "Paraiméadair Ghníomhacha",
    "active params": "Paraiméadair Ghníomhacha",
    "notes": "Nótaí",
    "cost (electricity)": "Costas (leictreachas)",
    "cost (price)": "Costas (praghas)",
}

LICENSE_VALUES = {
    "open": "Oscailte",
    "proprietary": "Dílseánaigh",
}
