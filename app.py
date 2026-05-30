from leaderboard.config import APP_ICON_PATH
from leaderboard.ui import build_app


app = build_app()


if __name__ == "__main__":
    app.launch(server_name="0.0.0.0", server_port=7860, favicon_path=str(APP_ICON_PATH))
