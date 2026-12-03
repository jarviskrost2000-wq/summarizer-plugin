from .pdf_export import Create_PDF
from .chunk import chunk
from .config import FOLDER, SUMMARY
from inference import summarize
import json, os

async def summarizer(path):
    try:
        os.makedirs(FOLDER, exist_ok=True)
        filename = os.path.basename(path)
        p = f"{FOLDER}/{SUMMARY}.jsonl"
        await chunk(path)
        await summarize()
        
        with open(p, "r") as f:
            for line in f:
                blob = json.loads(line)
            
        pdf = Create_PDF()
        for d in blob:
            pdf.add_section(title=d["title"], body=d["body"])
        output_path = pdf.save(filename)
        return{"success": True,
            "path": output_path, "message": "successful"}
                
    except FileNotFoundError:
        return{"success": False, "path": None, 
            "message": "File not found"}
                
    except Exception as e:
        return{"success": False, "path": None, 
            "message": "An error occurred while summarizing:{e}"+e}
                
    finally:
        os.remove(p)
        os.remove(f"{FOLDER}/{CHUNK}.jsonl")