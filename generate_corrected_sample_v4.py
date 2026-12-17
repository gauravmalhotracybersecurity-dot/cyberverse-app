import os
import subprocess
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY

print("=== GENERATING CORRECTED SAMPLE PDF (V4 - NO LISTITEM ERROR) ===\n")

os.makedirs("backend/static/samples", exist_ok=True)
output_path = "backend/static/samples/Breaking_Into_GRC_Sample_v4.pdf"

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
tip_style = ParagraphStyle('Tip', parent=body_style, fontSize=10, leftIndent=15, rightIndent=15, spaceBefore=10, spaceAfter=10, textColor=HexColor('#C99A3B'), fontName='Helvetica-Bold')
bullet_style = ParagraphStyle('Bullet', parent=body_style, leftIndent=15, spaceBefore=4, spaceAfter=4, bulletIndent=5)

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
story.append(Paragraph("I completed an MSc in Cyber Security, earned an ISO/IEC 27001 Provisional Auditor certification, and started building hands-on projects — including an open-source phishing detection tool — to prove I could apply what I was learning, not just pass an exam about it.", body_style))
story.append(Paragraph("GRC is one of the only corners of cybersecurity that actively rewards people who understand how a real business runs, because that's the entire job: translating business risk into controls people actually follow.", body_style))
story.append(Paragraph("If you're switching from operations, customer service, sales, teaching, finance, law, healthcare administration, or almost any process-heavy role, this book was written for you specifically.", body_style))
story.append(PageBreak())

# --- PAGE 3: CHAPTER 01 ---
story.append(Paragraph("01 • Why GRC, Why Now", heading_style))
story.append(Paragraph("The case for the least crowded door in cybersecurity.", subheading_style))
story.append(Paragraph("Most cybersecurity career advice pushes people toward the same crowded doors: SOC analyst, penetration tester, security engineer. All are legitimate paths — and all assume you're starting with, or willing to build, deep technical skills before anyone will consider hiring you.", body_style))
story.append(Paragraph("GRC is different. The job is fundamentally about people, process, and judgment — reading a regulation or framework, figuring out what it actually requires an organization to do, and making sure the right people do it consistently. That's a business skill wearing a security costume, and it's exactly why career-changers succeed in it at a higher rate than in more code-heavy security paths.", body_style))

story.append(Paragraph("Why career-changers specifically have an edge:", subheading_style))
story.append(Paragraph("• You already know how real organizations actually function — most technical-only candidates don't.", bullet_style))
story.append(Paragraph("• You've likely already dealt with process documentation, KPIs, or customer-facing accountability — core GRC muscle memory.", bullet_style))
story.append(Paragraph("• GRC interviews reward communication and judgment as much as technical recall — a strength for people with client- or customer-facing backgrounds.", bullet_style))
story.append(Paragraph("• Certifications in this space are built for working professionals, not full-time students — you can study around a job.", bullet_style))

story.append(Paragraph("PRACTITIONER TIP — SET THE RIGHT EXPECTATION", tip_style))
story.append(Paragraph("GRC is not an 'easy way into security.' It's a different way in — one that values a different set of strengths. Expect to study, expect early rejections, and expect the first role to be the hardest one to land.", quote_style))
story.append(PageBreak())

# --- PAGE 4: CHAPTER 02 ---
story.append(Paragraph("02 • What GRC Actually Means, Day to Day", heading_style))
story.append(Paragraph("Three disciplines, one job title — and what the work really looks like.", subheading_style))
story.append(Paragraph("'GRC' gets thrown around as if it's one job. It isn't. It's three connected disciplines — governance, risk, and compliance — and most roles sit closer to one than the others.", body_style))

story.append(Paragraph("The three pillars, in plain language:", subheading_style))
story.append(Paragraph("<b>Governance</b> — deciding what the rules should be: policies, standards, roles, and who's accountable for what.", body_style))
story.append(Paragraph("<b>Risk</b> — figuring out what could go wrong, how bad it would be, and what to do about it before it happens.", body_style))
story.append(Paragraph("<b>Compliance</b> — proving, with evidence, that the organization is actually following the rules it set (or that a regulator set for it).", body_style))

story.append(Spacer(1, 0.2 * inch))
compare_data = [
    ["DIMENSION", "GRC", "SOC ANALYST", "PEN TESTER"],
    ["Core question", "Are we following rules?", "Is something bad happening?", "Can I break in?"],
    ["Typical day", "Policy review, meetings", "Alert triage, log review", "Scanning, exploitation"],
    ["Entry-friendly?", "Yes — business skills transfer", "Moderate — tech baseline expected", "Low — deep tech skill required"]
]
ct = Table(compare_data, colWidths=[1.2*inch, 1.8*inch, 1.8*inch, 1.7*inch])
ct.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), HexColor('#0F1E3A')),
    ('TEXTCOLOR', (0,0), (-1,0), HexColor('#FFFFFF')),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 8),
    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('GRID', (0,0), (-1,-1), 0.5, HexColor('#DDDDDD')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [HexColor('#FFFFFF'), HexColor('#F9F9F9')]),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
]))
story.append(ct)
story.append(PageBreak())

# --- PAGE 5: CHAPTER 03 ---
story.append(Paragraph("03 • The Career-Changer's Advantage", heading_style))
story.append(Paragraph("The translation exercise that is the core of this book.", subheading_style))
story.append(Paragraph("This is the chapter most GRC books skip, because most GRC books are written by people who were already in IT. If you're coming from somewhere else entirely, the honest question is: what do you actually have that transfers?", body_style))

story.append(Paragraph("The Transferable-Skills Table", subheading_style))
matrix_data = [
    ["YOUR BACKGROUND", "WHAT YOU ACTUALLY DID", "HOW IT READS IN GRC"],
    ["Operations / Ecommerce", "Standardized processes, tracked KPIs", "Process governance, control documentation"],
    ["Customer Service", "Resolved issues, followed escalations", "Incident communication, procedure adherence"],
    ["Sales / Account Mgmt", "Negotiated contracts, managed vendors", "Third-party risk assessment, contract review"],
    ["Teaching / Training", "Designed curricula, explained topics", "Security awareness training design"],
    ["Finance / Accounting", "Reconciled records, supported audits", "Internal controls testing, evidence collection"]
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

story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph("Want the complete 90-day plan, the certification roadmap, and the exact portfolio projects to build?", ParagraphStyle('CTA', parent=body_style, fontSize=12, textColor=HexColor('#C99A3B'), fontName='Helvetica-Bold', alignment=TA_CENTER)))
story.append(Paragraph("Get the full book at grcwithgaurav.com/books", ParagraphStyle('CTALink', parent=body_style, fontSize=12, textColor=HexColor('#2DB7F5'), alignment=TA_CENTER)))

# Build PDF
doc.build(story)
print(f"[SUCCESS] Corrected Sample PDF generated at: {output_path}")

# ---------------------------------------------------------
# UPDATE BOOKS.HTML TO POINT TO V4
# ---------------------------------------------------------
print("\nUpdating books.html to point to V4...")
books_path = "backend/templates/books.html"
with open(books_path, "r", encoding="utf-8") as f:
    c = f.read()

c = c.replace("Breaking_Into_GRC_Sample.pdf", "Breaking_Into_GRC_Sample_v4.pdf")
c = c.replace("Breaking_Into_GRC_Sample_v2.pdf", "Breaking_Into_GRC_Sample_v4.pdf")
c = c.replace("Breaking_Into_GRC_Sample_v3.pdf", "Breaking_Into_GRC_Sample_v4.pdf")

with open(books_path, "w", encoding="utf-8") as f:
    f.write(c)
print("[FIXED] books.html now points to Breaking_Into_GRC_Sample_v4.pdf")

# Commit and push
subprocess.run(["git", "add", "-A"])
r = subprocess.run(["git", "commit", "-m", "Asset: Add corrected Breaking Into GRC sample v4 (fixed ListItem error)"], capture_output=True, text=True)
print(f"\n[COMMIT] {r.stdout.strip() if r.returncode == 0 else r.stderr.strip()}")
r = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"[PUSHED]" if r.returncode == 0 else f"[PUSH FAILED] {r.stderr}")
