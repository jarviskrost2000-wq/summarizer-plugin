from huggingface_hub import snapshot_download

MODEL_NAME = "google/flan-t5-small"

async def get_model():
    snapshot_download(MODEL_NAME)
