from reportlab.pdfgen import canvas

pdf = canvas.Canvas("documents/sample.pdf")

pdf.drawString(100, 750, "Enterprise AI Search")
pdf.drawString(100, 730, "This is my first PDF document.")
pdf.drawString(100, 710, "Budget is 500000.")

pdf.save()

print("sample.pdf yaratildi!")