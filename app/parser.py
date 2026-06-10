from pypdf import PdfReader

def extract_text(path):
    reader=PdfReader(path)
    text=""
    for page in reader.pages:
        page_text=page.extract_text()
        if page_text:
            text+=page_text+"\n"
    
    return text

def extract_txt_text(path):
    with open(path,"r",encoding="utf-8") as f:
        return f.read()