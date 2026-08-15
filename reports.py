from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet
from pathlib import Path
def make_pdf_report(d):
    path=Path(__file__).parent/"Management_Buddy_Report.pdf";styles=getSampleStyleSheet();doc=SimpleDocTemplate(str(path),pagesize=A4)
    story=[Paragraph("Management Buddy",styles["Title"]),Paragraph("AI-Based Predictive Decision-Making System for Colleges",styles["Heading2"]),Spacer(1,15),
           Paragraph(f"Students: {d['students']}",styles["BodyText"]),Paragraph(f"Average Attendance: {d['attendance']:.1f}%",styles["BodyText"]),Paragraph(f"Placement Rate: {d['placement']:.1f}%",styles["BodyText"]),Paragraph(f"Latest Applications: {d['applications']}",styles["BodyText"]),Spacer(1,15),Paragraph("Alerts",styles["Heading2"])]
    for a in d["alerts"] or ["No major alerts detected."]:story.append(Paragraph(a,styles["BodyText"]))
    doc.build(story);return str(path)
