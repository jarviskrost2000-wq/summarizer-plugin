from .pdf_export import Create_PDF
from .chunk import chunk
from .config import FOLDER, SUMMARY
from inference import summarize
import json, os

async def summarizer(path):
    os.makedirs(FOLDER, exist_ok=True)
    filename = os.path.basename(path)
    p = f"{FOLDER}/{SUMMARY}.jsonl"
    try:
        await chunk(path)
        await summarize()
    except Exception as e:
        return{"message":"Couldn't load model or chunk the file",
            "success": False, "path": None}
    try:
        with open(p, "r") as f:
            blob = json.load(f)
    except Exception as e:
        return{"message":"Couldn't load summary",
            "success": False, "path": None}
    try:
        pdf = Create_PDF()
        for d in blob["summary"]:
            pdf.await add_section(title=d["title"], body=d["body"])
        output_path = pdf.await save(filename)
    except Exception as e:
        return{"success": True,
            "path": output_path, "message": "successful"}
    