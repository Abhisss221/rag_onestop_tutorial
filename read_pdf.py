from pypdf import PdfReader

reader = PdfReader("Abhishek_chhabra_.pdf")
text = ""

for page in reader.pages:
    text += page.extract_text()+'\n'

print(text)