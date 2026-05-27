from pypdf import PdfReader

def extract_text_from_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def chunk_text(text, chunk_size=500, overlap=50):
    """
    PDF se extracted text ko chunks me divide karta hai
    chunk_size: har chunk kitna bada hoga (characters me)
    overlap: chunks ke beech kitna overlap hoga
    """
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap
    
    return chunks


# Resume PDF path
pdf_path = "dummy_rag_pdf.pdf"

# Extract text
resume_text = extract_text_from_pdf(pdf_path)

print("=" * 60)
print("EXTRACTED TEXT (Pehle 500 characters):")
print("=" * 60)
print(resume_text[:500])

# Perform chunking
chunks = chunk_text(resume_text, chunk_size=500, overlap=50)

print("\n" + "=" * 60)
print(f"TOTAL CHUNKS: {len(chunks)}")
print("=" * 60)

# Print har chunk
for i, chunk in enumerate(chunks, 1):
    print(f"\n--- CHUNK {i} ---")
    print(chunk)
    print()