from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor

styles = getSampleStyleSheet()

title_style = styles["Heading1"]
title_style.alignment = TA_CENTER
title_style.textColor = HexColor("#2563EB")

heading = styles["Heading2"]
heading.textColor = HexColor("#1D4ED8")

normal = styles["BodyText"]


def generate_report(filename, analysis, local_score, skills, missing):

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("AI Resume Analyzer Report", title_style))
    story.append(Spacer(1, 20))

    story.append(Paragraph(
        f"<b>AI ATS Score:</b> {analysis['ats_score']}/100",
        normal
    ))

    story.append(Paragraph(
        f"<b>Resume ATS Score:</b> {local_score}/100",
        normal
    ))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Resume Summary", heading))
    story.append(Paragraph(analysis["summary"], normal))
    story.append(Spacer(1, 15))

    story.append(Paragraph("Strengths", heading))

    for item in analysis["strengths"]:
        story.append(Paragraph(f"• {item}", normal))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Missing Skills", heading))

    for item in analysis["missing_skills"]:
        story.append(Paragraph(f"• {item}", normal))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Detected Skills", heading))

    for skill in skills:
        story.append(Paragraph(f"• {skill}", normal))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Missing Resume Sections", heading))

    for item in missing:
        story.append(Paragraph(f"• {item}", normal))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Suggestions", heading))

    for item in analysis["suggestions"]:
        story.append(Paragraph(f"• {item}", normal))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Technologies to Learn", heading))

    for tech in analysis["technologies"]:
        story.append(Paragraph(f"• {tech}", normal))

    story.append(Spacer(1, 15))

    story.append(Paragraph("Interview Questions", heading))

    for i, q in enumerate(
        analysis["interview_questions"],
        start=1
    ):
        story.append(Paragraph(f"{i}. {q}", normal))

    doc.build(story)