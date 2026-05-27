from leaderboard.i18n import en, ga
from leaderboard.i18n.languages import DEFAULT_LANGUAGE, LANGUAGE_ALIASES


LOCALIZATIONS = {
    "English": en,
    "Gaeilge": ga,
}

LANGUAGE_CHOICES = list(LOCALIZATIONS.keys())


def normalize_language(value):
    if value is None:
        return DEFAULT_LANGUAGE

    normalized = str(value).strip().lower()
    return LANGUAGE_ALIASES.get(normalized, DEFAULT_LANGUAGE)


def get_text(language):
    return LOCALIZATIONS[normalize_language(language)].TEXT


def get_table_headers(language):
    return getattr(LOCALIZATIONS[normalize_language(language)], "TABLE_HEADERS", {})


def get_license_values(language):
    return getattr(LOCALIZATIONS[normalize_language(language)], "LICENSE_VALUES", {})


def get_all_labels():
    return {
        localization.TEXT.get("all_label", "All").strip().lower()
        for localization in LOCALIZATIONS.values()
    }


def get_raw_license_value(value):
    value_text = str(value).strip().lower()
    for localization in LOCALIZATIONS.values():
        for raw, translated in getattr(localization, "LICENSE_VALUES", {}).items():
            if translated.strip().lower() == value_text:
                return raw
    return None
