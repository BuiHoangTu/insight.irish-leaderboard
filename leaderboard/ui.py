from pathlib import Path

import gradio as gr

from leaderboard.config import ALL_SENTINEL, DEFAULT_DIRECTION, DEFAULT_SORT
from leaderboard.data import fetch_data
from leaderboard.filters import (
    apply_filters,
    display_license_value,
    get_display_license_choices,
    get_display_sort_choices,
    get_license_choices,
    get_sort_choices,
    license_filter_to_raw,
    sort_choice_to_raw,
)
from leaderboard.i18n import DEFAULT_LANGUAGE, LANGUAGE_CHOICES, get_text, normalize_language
from leaderboard.render import render_header_html, render_logos_html, render_stats_html, render_table_html


CSS_PATH = Path(__file__).resolve().parent.parent / "static" / "custom.css"
SORT_DIRECTIONS = ["Ascending", "Descending"]


def load_custom_css():
    return CSS_PATH.read_text()


def language_from_request(request: gr.Request | None):
    if request is None:
        return DEFAULT_LANGUAGE

    query_params = getattr(request, "query_params", {}) or {}
    return normalize_language(query_params.get("lang"))


def get_display_sort_direction_choices(language):
    directions = get_text(language).get("sort_directions", {})
    return [(directions.get(direction, direction), direction) for direction in SORT_DIRECTIONS]


def sort_direction_to_raw(value):
    if value in SORT_DIRECTIONS:
        return value

    value_text = str(value or "").strip().lower()
    for language in LANGUAGE_CHOICES:
        directions = get_text(language).get("sort_directions", {})
        for raw, display in directions.items():
            if display.strip().lower() == value_text:
                return raw

    return DEFAULT_DIRECTION


def refresh_all(language, search, license_filter, sort_by, sort_dir, force_refresh=False):
    safe_language = normalize_language(language)
    t = get_text(safe_language)
    df, updated, error = fetch_data(force=force_refresh)

    license_choices = get_license_choices(df)
    display_license_choices = get_display_license_choices(license_choices, safe_language)
    sort_choices = get_sort_choices(df)
    display_sort_choices = get_display_sort_choices(sort_choices, safe_language)
    display_sort_dir_choices = get_display_sort_direction_choices(safe_language)

    safe_search = search if search is not None else ""
    safe_license = license_filter_to_raw(license_filter, license_choices)
    all_label = t.get("all_label", ALL_SENTINEL)
    safe_display_license = (
        all_label
        if safe_license == ALL_SENTINEL
        else display_license_value(safe_license, safe_language)
    )
    safe_sort = sort_choice_to_raw(sort_by, sort_choices)
    safe_dir = sort_direction_to_raw(sort_dir)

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
        gr.update(label=t["language_label"], choices=LANGUAGE_CHOICES, value=safe_language),
        gr.update(label=t["search_label"], placeholder=t["search_placeholder"], value=safe_search),
        gr.update(label=t["license_label"], choices=display_license_choices, value=safe_display_license),
        gr.update(label=t["sort_label"], choices=display_sort_choices, value=safe_sort),
        gr.update(label=None, choices=display_sort_dir_choices, value=safe_dir),
        gr.update(value=t["refresh_label"]),
        gr.Tab(label=t["leaderboard_tab"]),
        gr.Tab(label=t["methodology_tab"]),
        gr.Tab(label=t["submit_tab"]),
    )


def build_app():
    df_init, updated_init, error_init = fetch_data(force=True)
    license_choices_init = get_license_choices(df_init)
    sort_choices_init = get_sort_choices(df_init)
    t = get_text(DEFAULT_LANGUAGE)

    with gr.Blocks(theme=gr.themes.Default(), title=t["title"], css=load_custom_css()) as app:
        with gr.Column(elem_classes=["main-shell"]):
            with gr.Group(elem_classes=["hero"]):
                with gr.Row(equal_height=False, elem_classes=["hero-top"]):
                    with gr.Column(scale=1, min_width=320):
                        header_html = gr.HTML(render_header_html(DEFAULT_LANGUAGE))
                    with gr.Column(scale=0, min_width=175, elem_classes=["language-control-shell"]):
                        language_dropdown = gr.Dropdown(
                            choices=LANGUAGE_CHOICES,
                            value=DEFAULT_LANGUAGE,
                            label=t["language_label"],
                            allow_custom_value=False,
                            filterable=False,
                            interactive=True,
                            elem_classes=["language-control"],
                        )

            with gr.Tabs():
                with gr.Tab(t["leaderboard_tab"]) as leaderboard_tab:
                    with gr.Group(elem_classes=["content-shell"]):
                        with gr.Group(elem_classes=["table-card"]):
                            with gr.Row(equal_height=False, elem_classes=["filter-toolbar"]):
                                with gr.Column(scale=3, min_width=240):
                                    search = gr.Textbox(
                                        label=t["search_label"],
                                        placeholder=t["search_placeholder"],
                                        value="",
                                        lines=1
                                    )

                                with gr.Column(scale=1, min_width=150):
                                    license_filter = gr.Dropdown(
                                        choices=license_choices_init,
                                        value=ALL_SENTINEL,
                                        label=t["license_label"],
                                        allow_custom_value=False,
                                        interactive=True
                                    )

                                with gr.Column(scale=1, min_width=150):
                                    sort_by = gr.Dropdown(
                                        choices=sort_choices_init,
                                        value=DEFAULT_SORT,
                                        label=t["sort_label"],
                                        allow_custom_value=False,
                                        interactive=True
                                    )

                                with gr.Column(scale=1, min_width=190):
                                    sort_dir = gr.Radio(
                                        choices=get_display_sort_direction_choices(DEFAULT_LANGUAGE),
                                        value=DEFAULT_DIRECTION,
                                        label=""
                                    )

                                with gr.Column(scale=0, min_width=150, elem_classes=["refresh-control"]):
                                    refresh_btn = gr.Button(t["refresh_label"], variant="secondary")

                            stats_html = gr.HTML(render_stats_html(DEFAULT_LANGUAGE, df_init, updated_init))
                            warning_md = gr.Markdown(
                                "" if not error_init else f"⚠️ **Warning:** {error_init}",
                                elem_id="warning-box"
                            )
                            table_html = gr.HTML(render_table_html(df_init, DEFAULT_LANGUAGE))
                            rank_md = gr.Markdown(t["rank_explanation"], elem_classes=["notice-text"])

                with gr.Tab(t["methodology_tab"]) as methodology_tab:
                    with gr.Group(elem_classes=["light-card"]):
                        methodology_title = gr.Markdown("## " + t["methodology_title"])
                        methodology_body = gr.Markdown(t["methodology_body"])

                with gr.Tab(t["submit_tab"]) as submit_tab:
                    with gr.Group(elem_classes=["light-card"]):
                        submit_title = gr.Markdown("## " + t["submit_title"])
                        submit_body = gr.Markdown(t["submit_body"])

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

        app.load(
            fn=load_from_url,
            inputs=[search, license_filter, sort_by, sort_dir],
            outputs=outputs,
            js=canonicalize_language_url_js,
        )

    return app
