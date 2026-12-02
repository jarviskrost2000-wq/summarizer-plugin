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
        for chunk in chunks:
            with open(f"{FOLDER}/{CHUNK}.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps(chunk, ensure_ascii=False) + "\n")
        
        

#{"page": 1, "type": "Title", "text": "What is a Plant?"}
#{"page": 1, "type": "NarrativeText", "text": "A plant is a living organism that makes its own food through photosynthesis. It has roots, stems, and leaves."}
#{"page": 1, "type": "Title", "text": "Classification"}
#{"page": 1, "type": "NarrativeText", "text": "Plants are classified into flowering plants and non-flowering plants. Flowering plants produce seeds inside flowers."}
#{"page": 2, "type": "Title", "text": "Uses of Plants"}
#{"page": 2, "type": "NarrativeText", "text": "Plants are used for food, medicine, and shelter. They also produce oxygen which humans need to breathe."}
#{"page": 2, "type": "ListItem", "text": "Food - Cassava, Yam, Rice"}
#{"page": 2, "type": "ListItem", "text": "Medicine - Bitter leaf, Scent leaf"}