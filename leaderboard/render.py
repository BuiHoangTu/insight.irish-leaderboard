from html import escape

from leaderboard.config import LOGO_UCC, LOGO_UDARAS, LOGO_UL
from leaderboard.filters import display_license_value, display_table_header, format_cell, get_license_col
from leaderboard.i18n import get_text


def render_table_html(df, language):
    t = get_text(language)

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
    t = get_text(language)
    return f"""
    <div class="hero-copy">
        <div class="hero-title">{escape(t["title"])}</div>
        <div class="hero-subtitle">{escape(t["subtitle"])}</div>
    </div>
    """


def render_stats_html(language, df, updated):
    t = get_text(language)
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
    t = get_text(language)
    logo_links = t["logo_links"]
    return f"""
    <div class="logos-wrap">
        <a href="{escape(logo_links["udaras"])}" target="_blank" rel="noopener noreferrer">
            <img src="{LOGO_UDARAS}" alt="Údarás na Gaeltachta" onerror="this.style.display='none'">
        </a>
        <a href="{escape(logo_links["ucc"])}" target="_blank" rel="noopener noreferrer">
            <img src="{LOGO_UCC}" alt="UCC" onerror="this.style.display='none'">
        </a>
        <a href="{escape(logo_links["ul"])}" target="_blank" rel="noopener noreferrer">
            <img src="{LOGO_UL}" alt="University of Limerick" onerror="this.style.display='none'">
        </a>
    </div>
    <div class="logos-caption">{escape(t["attribution"])}</div>
    """
