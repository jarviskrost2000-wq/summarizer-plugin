from .config import FOLDER, CHUNK
import fitz, json, os
from unstructured.partition.text import partition_text
from unstructured.chunking.title import chunk_by_title

async def chunk(path):
    os.makedirs(FOLDER, exist_ok=True)
    doc = fitz.open(path)
    for page in doc:
        text = page.get_text()
        elements = partition_text(text)
        chunks = chunk_by_title(elements, max_characters=2000)
        with open(f"{FOLDER}/{CHUNK}.jsonl", "a", encoding="utf-8") as f:
            current_title = "Untitled"
            current_text =""
            for chunk in chunks:
                if chunk.category == "Title":
                    if current_text.strip():
                        f.write(json.dumps({"title": current_title, "text": current_text.strip()}, ensure_ascii=False) + "\n")
                    current_title = chunk.text.strip()
                    current_text =""
                else:
                    current_text += " " + chunk.text.strip()
            if current_text.strip():
                f.write(json.dumps({"title": current_title, "text": current_text.strip()}, ensure_ascii=False) + "\n")