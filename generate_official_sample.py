import os
import subprocess
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, ListFlowable, ListItem
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

print("=== GENERATING OFFICIAL SAMPLE PDF (V2) ===\n")

os.makedirs("backend/static/samples", exist_ok=True)
# Use a NEW filename to completely bypass browser cache
output_path = "backend/static/samples/Breaking_Into_GRC_Sample_v2.pdf"

doc = SimpleDocTemplate(output_path, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
styles = getSampleStyleSheet()
story = []

# Brand Styles
title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=28, textColor=HexColor('#0F1E3A'), alignment=TA_CENTER, spaceAfter=20, fontName='Helvetica-Bold')
subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=14, textColor=HexColor('#C99A3B'), alignment=TA_CENTER, spaceAfter=40, fontName='Helvetica')
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=18, textColor=HexColor('#0F1E3A'), spaceBefore=24, spaceAfter=12, fontName='Helvetica-Bold')
subheading_style = ParagraphStyle('SubHeading', parent=styles['Heading3'], fontSize=14, textColor=HexColor('#2DB7F5'), spaceBefore=16, spaceAfter=8, fontName='Helvetica-Bold')
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=11, leading=16, spaceAfter=12, textColor=HexColor('#333333'), alignment=TA_JUSTIFY, fontName='Helvetica')
quote_style = ParagraphStyle('Quote', parent=body_style, fontSize=11, leftIndent=20, rightIndent=20, spaceBefore=12, spaceAfter=12, textColor=HexColor('#666666'), fontName='Helvetica-Oblique')

# --- PAGE 1: COVER ---
story.append(Spacer(1, 2 * inch))
story.append(Paragraph("BREAKING INTO GRC", title_style))
story.append(Paragraph("A Career-Changer's Guide to Cybersecurity Governance, Risk & Compliance", subtitle_style))
story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph("By Gaurav Malhotra", ParagraphStyle('Author', parent=styles['Normal'], fontSize=14, alignment=TA_CENTER, textColor=HexColor('#666666'), fontName='Helvetica-Bold')))
story.append(Paragraph("MSc Cyber Security | ISO/IEC 27001 Provisional Auditor (ISMS)", ParagraphStyle('AuthorCreds', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER, textColor=HexColor('#999999'))))
story.append(Spacer(1, 2.5 * inch))
story.append(Paragraph("SAMPLE PREVIEW", ParagraphStyle('Sample', parent=styles['Normal'], fontSize=12, alignment=TA_CENTER, textColor=HexColor('#C99A3B'), fontName='Helvetica-Bold')))
story.append(PageBreak())

# --- PAGE 2: INTRODUCTION ---
story.append(Paragraph("Introduction: My Own Way Into GRC", heading_style))
story.append(Paragraph("I didn't start in cybersecurity. For most of a decade, I managed ecommerce operations — KPIs, customer service processes, vendor coordination, and enough spreadsheets to last a lifetime. None of that looked like a security career from the outside.", body_style))
story.append(Paragraph("From the inside, it was the exact training I needed for GRC; I just didn't have a name for it yet.", body_style))
story.append(Paragraph("What actually got me in wasn't a bootcamp or a lucky referral. It was recognizing that governing a business process, documenting it for consistency, and making sure people followed it under audit scrutiny — which is what I'd been doing in operations for years — is structurally the same work as governing a security control. The vocabulary was different. The underlying skill wasn't.", body_style))
story.append(Paragraph("GRC is one of the only corners of cybersecurity that actively rewards people who understand how a real business runs, because that's the entire job: translating business risk into controls people actually follow.", body_style))
story.append(Paragraph("If you're switching from operations, customer service, sales, teaching, finance, law, healthcare administration, or almost any process-heavy role, this book was written for you specifically.", body_style))
story.append(PageBreak())

# --- PAGE 3: CHAPTER 3 - THE TRANSLATION SECRET ---
story.append(Paragraph("Chapter 3: The Career-Changer's Advantage", heading_style))
story.append(Paragraph("The translation exercise that is the core of this book.", subheading_style))
story.append(Paragraph("This is the chapter most GRC books skip, because most GRC books are written by people who were already in IT. If you're coming from somewhere else entirely, the honest question is: what do you actually have that transfers? The answer is almost always more than you think — you just haven't had to translate it into security language before.", body_style))

story.append(Paragraph("The Transferable-Skills Table", subheading_style))
story.append(Paragraph("Find the row closest to your background, then use the exact GRC-facing language in the third column on your resume, in interviews, and in how you describe yourself on LinkedIn.", body_style))

matrix_data = [
    ["YOUR BACKGROUND", "WHAT YOU ACTUALLY DID", "HOW IT READS IN GRC"],
    ["Operations / Ecommerce", "Standardized processes, tracked KPIs, ensured audit-readiness", "Process governance, control documentation, operational risk monitoring"],
    ["Customer Service", "Resolved issues under pressure, followed escalation procedures", "Incident communication, procedure adherence, data-handling awareness"],
    ["Sales / Account Mgmt", "Negotiated contracts, managed vendor relationships, tracked SLAs", "Third-party / vendor risk assessment, contract review support"],
    ["Teaching / Training", "Designed curricula, explained complex topics to varied audiences", "Security awareness training design and delivery"],
    ["Finance / Accounting", "Reconciled records, followed internal controls, supported audits", "Internal controls testing, SOX/audit support, evidence collection"]
]

mt = Table(matrix_data, colWidths=[1.6*inch, 2.4*inch, 2.5*inch])
mt.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor('#0F1E3A')),
    ('TEXTCOLOR', (0,0), (-1,0), HexColor('#FFFFFF')),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('GRID', (0,0), (-1,-1), 0.5, HexColor('#DDDDDD')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor('#FFFFFF'), HexColor('#F9F9F9')]),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
]))
story.append(mt)

story.append(Spacer(1, 0.3 * inch))
story.append(Paragraph("Why this works better than generic advice", subheading_style))
story.append(Paragraph("Generic career advice tells you to 'highlight your transferable skills' without telling you which words a GRC hiring manager is actually scanning for. The right column above isn't a soft rephrasing — it's the specific vocabulary used in real GRC job postings and control frameworks.", body_style))

story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph("Want the complete 90-day plan, the certification roadmap, and the exact portfolio projects to build?", ParagraphStyle('CTA', parent=body_style, fontSize=12, textColor=HexColor('#C99A3B'), fontName='Helvetica-Bold', alignment=TA_CENTER)))
story.append(Paragraph("Get the full book at grcwithgaurav.com/books", ParagraphStyle('CTALink', parent=body_style, fontSize=12, textColor=HexColor('#2DB7F5'), alignment=TA_CENTER)))

# Build PDF
doc.build(story)
print(f"[SUCCESS] Premium Sample PDF generated at: {output_path}")

# ---------------------------------------------------------
# UPDATE BOOKS.HTML TO POINT TO THE NEW V2 FILE
# ---------------------------------------------------------
print("\nUpdating books.html to point to the new V2 file...")
books_path = "backend/templates/books.html"
with open(books_path, "r", encoding="utf-8") as f:
    c = f.read()

# Replace any old sample links with the new v2 link
c = c.replace("Breaking_Into_GRC_Sample.pdf", "Breaking_Into_GRC_Sample_v2.pdf")

with open(books_path, "w", encoding="utf-8") as f:
    f.write(c)
print("[FIXED] books.html now points to Breaking_Into_GRC_Sample_v2.pdf")

# Commit and push
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "Asset: Add official Breaking Into GRC sample v2 and update link"], capture_output=True, text=True)
print(f"\n[COMMIT] {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"[PUSHED]" if r.returncode == 0 else f"[PUSH FAILED] {r.stderr}")
