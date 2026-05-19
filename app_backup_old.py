import pandas as pd
import gradio as gr

DATASET_URL = (
    "https://huggingface.co/datasets/Abhyudaya101/Irish_LLM_Leaderboard/"
    "resolve/main/Irish%20AI%20Leaderboard%20-%20Sheet1.csv"
)

df = pd.read_csv(DATASET_URL)

# Remove spreadsheet artefacts
df = df.loc[:, ~df.columns.astype(str).str.contains("^Unnamed")]

# Keep only valid rows
df = df.dropna(subset=["Rank", "License", "Model"])

with gr.Blocks() as demo:
    gr.Markdown("# 🇮🇪 Irish LLM Leaderboard")
    gr.Markdown(
        "This leaderboard compares large language models on Irish-focused benchmarks, "
        "including IRLBench, IrishQA, Irish-BLiMP, IrishMultiJail, and Irish GDPval."
    )
    gr.Dataframe(df, interactive=False)

# Important for Docker/server:
demo.launch(server_name="0.0.0.0", server_port=7860)
