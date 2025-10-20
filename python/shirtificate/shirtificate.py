from fpdf import FPDF


name = input("Name: ")
pdf = FPDF()
pdf.add_page()
pdf.image("shirtificate.png", x=10, y=30)
pdf.set_font("helvetica", "B", 40)
pdf.cell(110, 10, "CS50 shirtificate", "B", center=True)
pdf.set_font("helvetica", "B", 30)
pdf.set_text_color(255, 255, 255)
pdf.cell(112, 180, f"{name} took CS50", center=True)
pdf.output("shirtificate.pdf")
