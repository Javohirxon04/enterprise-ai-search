from backend.app.document_processor.service import DocumentProcessor

processor = DocumentProcessor()

print("===== TXT =====")
txt_doc = processor.load("documents/sample.txt")
print(txt_doc.content)
print(txt_doc.metadata)

print("\n===== PDF =====")
pdf_doc = processor.load("documents/sample.pdf")
print(pdf_doc.content)
print(pdf_doc.metadata)