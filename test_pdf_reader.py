from backend.app.document_processor.readers.pdf_reader import PDFReader

reader = PDFReader()

doc = reader.read("documents/sample.pdf")

print(doc.content)
print(doc.metadata)