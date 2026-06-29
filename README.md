# Insight Irish Leaderboard

This project hosts a Gradio-based leaderboard for Irish AI/LLM model evaluation. The app reads its dataset from [leaderboard/data/data.csv](leaderboard/data/data.csv) and renders the UI with localized text and styling.

## Quick start

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app locally:

```bash
python app.py
```

The app will be available on port 7860.

## Deployment and data updates

Use the scripts below depending on what changed:

- `deploy.sh`
  - Rebuilds the Docker image and redeploys the container.
  - Use this when you change application code, Docker configuration, static assets, or the dataset that should be baked into the image.

- `update_data.sh`
  - Copies only the latest CSV data into the running container.
  - Use this when you only need to update [leaderboard/data/data.csv](leaderboard/data/data.csv) without rebuilding the whole image.

## Project structure

- `app.py` — application entry point.
- `Dockerfile` — container build definition for the app.
- `requirements.txt` — Python dependencies.
- `deploy.sh` — rebuild and redeploy the Docker container.
- `update_data.sh` — update the live container's leaderboard data file.
- `leaderboard/` — core application package.
  - `leaderboard/data/` — dataset files, including the leaderboard CSV.
  - `leaderboard/i18n/` — localization strings for English and Irish.
  - `leaderboard/ui.py` — Gradio UI and app wiring.
  - `leaderboard/render.py` — HTML rendering helpers.
  - `leaderboard/filters.py` — filtering and sorting logic.
- `logos/` — logo assets used in the UI.
- `static/` — CSS and favicon assets.
