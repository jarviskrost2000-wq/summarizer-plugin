from pathlib import Path
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "google/flan-t5-small"
save_path = Path(__file__).parent / "t5-small"

def save_model():
    global model_name, save_path
    if save_path.exists():
        #tokenizer = AutoTokenizer.from_pretrained(save_path)
        #model = AutoModelForSeq2SeqLM.from_pretrained(save_path)
        pass
    else:
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        tokenizer.save_pretrained(save_path)
        model.save_pretrained(save_path)
