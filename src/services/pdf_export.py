import fitz, os
from .config import FOLDER

class Create_PDF:
    def __init__():
        self.doc = fitz.open()
        self.page = self.doc.new_page(width=595, height=842)
        self.y = 80
        
    async def add_section(self, title, body):
        self.page.insert_text((70, self.y), title, fontsize=20, color=(0,0,0))
        self.y += 30
        self.page.insert_text((70, y), body, fontsize=12)
        self.y += 60 
        
    async def save(self, filename):
        os.makedirs(FOLDER, exist_ok=True)
        storage_path = f"{FOLDER}/{filename}.pdf"
        self.doc.save(storage_path)
        self.doc.close()
        return storage_path
    
        