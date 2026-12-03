from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from .config import FOLDER, SUMMARY, CHUNK
import json, os

tokenizer = AutoTokenizer.from_pretrained("models/t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("models/t5-small")

async def summarize():
    global tokenizer, model
    chunk_path = f"{FOLDER}/{CHUNK}.jsonl"
    summary_path = f"{FOLDER}/{SUMMARY}.jsonl"
    with open(chunk_path, "r") as f:
        for line in f:
            blob = json.loads(line)
    for b in blob:
        inputs = tokenizer(b["text"], return_tensors="pt", max_length=600, truncation=True)
        outputs = model.generate(
            **inputs,
            max_length=100,
            min_length=50,
            num_beams=4,
            early_stopping=True
        )
        body = tokenizer.decode(outputs[0], skip_special_tokens=True)
        with open(summary_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"title": b["title"], "body": body}, ensure_ascii=False) +"\n")
    #Delete FOLDER/CHUNK.jsonl