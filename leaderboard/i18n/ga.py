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
    "rank_explanation": (
        "Tá an **Rang** bunaithe ar an scór **Meán**,é féin bunaithe ar na scóir go léir le feiceáil sa tábla."
    ),
    "methodology_title": "ModhOibre Chlár Ceannais LLM na Gaeilge",
    "methodology_body": """
Déanann an clár ceannais seo tagarmharcáil ar shamhlacha móra teanga (LLManna) i dtascanna a dhíríonn ar an nGaeilge. Tá an Ghaeilge, atá aicmithe ag UNESCO mar theanga atá cinnte i mbaol, i gcontúirt bheith fágaithe ar gcúl i ré na hIntleachta Saorga Gineadaí de bharr ghanntanas na n-acmhainní teangeolaíocha. Tá sé mar aidhm ag an gclár ceannais seo feidhmíocht na LLManna sa teanga a mheas agus a rianú thar mórán gnéithe.

### Tagarmharcanna

**IRLBench**  
Faighte ó Ardteistiméireacht na hÉireann 2024. Clúdaíonn an tacar sonraí 12 ábhar ionadaíocha agus déanann sé measúnú ar chumas giniúna fadfhoirme agus ar chumas réasúnaíochta, agus tugann sé measúnú cuimsitheach araon ar chruinneas na bhfreagraí agus ar dhílseacht teanga.

**IrishQA**  
Tacar sonraí freagartha ceisteanna ilrogha ar thopaicí a bhaineann le hÉirinn agus lena saintréithe cultúrtha — le 400 péire ceist-fhreagra san iomlán. Gabhann alt le gach péire ina bhfuil an t-eolas comhthéacsach is gá chun an cheist a fhreagairt.

**Irish-BLiMP**  
Tacar sonraí ina bhfuil 1,020 péire íosta abairtí, ag clúdach tacsanomaíochta de 11 ghné theangeolaíoch agus 102 paraidím.

**Silicon in Irish**  
Sraith de 1,341 tástáil thar 25 gné ghramadaí — gach rud ó iolrú bunúsach ainmfhocal go foirmeacha casta briathra, agus gach rud idir eatarthu.

**IrishMultiJail (TBU)**  
Tagarmharc beartaithe a dhíreoidh ar shábháilteacht ilteangach agus ar dhúshlántacht in aghaidh briseadh príosúin (jailbreak) i gcás leideanna i nGaeilge nó i gcomhthéacs Éireannach.

**Irish GDPval (TBU)**  
Tagarmharc beartaithe a dhíreoidh ar an nGaeilge agus ar chumais a bhaineann le hÉirinn, de chineál GDPval.

### Comhiomlánú

Comhiomlánaítear na scóir ó na tagarmharcanna i rangú foriomlán, **Meán**.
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
    "average": "Meán",
    "cost (electricity)": "Costas (leictreachas)",
    "cost (price)": "Costas (praghas)",
}

LICENSE_VALUES = {
    "open": "Oscailte",
    "proprietary": "Dílseánaigh",
}
