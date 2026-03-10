from fpdf import FPDF
import datetime

def create_report(total, crack, spalling, risk):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=16)

    pdf.cell(200,10,txt="Concrete Inspection Report",ln=True)

    pdf.set_font("Arial", size=12)

    pdf.cell(200,10,txt=f"Date: {datetime.datetime.now()}",ln=True)

    pdf.cell(200,10,txt=f"Total Defects: {total}",ln=True)
    pdf.cell(200,10,txt=f"Cracks: {crack}",ln=True)
    pdf.cell(200,10,txt=f"Spalling: {spalling}",ln=True)
    pdf.cell(200,10,txt=f"Risk Score: {risk}",ln=True)

    filename=f"reports/report_{datetime.datetime.now().timestamp()}.pdf"

    pdf.output(filename)

    return filename