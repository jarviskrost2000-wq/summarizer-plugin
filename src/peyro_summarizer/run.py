from .pdf_export import Create_PDF
from .chunk import chunk
from .config import FOLDER, SUMMARY
from .inference import summarize
from .models.model_manager import get_model
import json, os

async def summarizer(path):
    try:
        os.makedirs(FOLDER, exist_ok=True)
        filename = os.path.basename(path)
        p = f"{FOLDER}/{SUMMARY}.jsonl"
        await get_model()
        yield{"message":"Loaded Model", "path": None, "success": None}
        await chunk(path)
        await summarize()
        yield{"message":"Finished Summary", "path": None, "success": None}
        
        blob = []
        with open(p, "r") as f:
            for line in f:
                blob.append(json.loads(line))
            
        pdf = Create_PDF()
        for d in blob:
            pdf.add_section(title=d["title"], body=d["body"])
        yield{"message":"Creating pdf", "path": None, "success": None}
        output_path = pdf.save(filename)
        yield{"success": True,
            "path": output_path, "message": "successful"}
                
    except FileNotFoundError:
        yield{"success": False, "path": None, 
            "message": "File not found"}
                
    except Exception as e:
        yield{"success": False, "path": None, 
            "message": f"An error occurred while summarizing:{e}"}
                
    finally:
        os.remove(p)
        os.remove(f"{FOLDER}/{CHUNK}.jsonl")