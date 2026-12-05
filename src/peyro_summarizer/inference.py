from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from .config import FOLDER, SUMMARY, CHUNK
import json, os, torch

MODEL_NAME = "google/flan-t5-small"
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
model.eval()

async def summarize():
    chunk_path = f"{FOLDER}/{CHUNK}.jsonl"
    summary_path = f"{FOLDER}/{SUMMARY}.jsonl"
    blobs = []
    with open(chunk_path, "r") as f:
        for line in f:
            blobs.append(json.loads(line))
    for b in blobs:
        inputs = tokenizer(b["text"], return_tensors="pt", truncation=True, max_length=512)
        with torch.no_grad():
            output_ids = model.generate(**inputs, max_new_tokens=100)

        outputs = tokenizer.decode(output_ids[0], skip_special_tokens=True)
        body = tokenizer.decode(outputs[0], skip_special_tokens=True)
        with open(summary_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"title": b["title"], "body": body}, ensure_ascii=False) +"\n")