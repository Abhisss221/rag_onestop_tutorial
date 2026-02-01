from pypdf import PdfReader

reader = PdfReader("Abhishek_chhabra_.pdf")
text = ""

for page in reader.pages:
    text += page.extract_text()+'\n'

# print(len(text))


def chunking(text,chunk_size = 500, over_laping = 100):
    
    chunks = []
    start = 0 
    while start<len(text) :
        end = start+chunk_size
        chunks.append(text[start:end])
        start = end - over_laping
    return chunks

chunks = chunking(text)
# print(len(chunks))
