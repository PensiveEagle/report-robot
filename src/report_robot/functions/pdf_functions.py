from fpdf import FPDF
import os

def setup_pdf_doc(font_family: str = "Helvetica", font_size: int = 20) -> FPDF:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font(font_family, size=font_size)
    return pdf

def write_pdf(pdf: FPDF, pdf_dir: str, filename: str) -> None:
    os.makedirs(pdf_dir, exist_ok=True)
    pdf.output(f"{pdf_dir}/{filename}.pdf")