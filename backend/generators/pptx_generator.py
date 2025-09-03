import os
from pptx import Presentation
from pptx.util import Inches, Pt

def split_into_slides_from_markdown(md: str):
    """
    Create slides on each H2 '## ' heading.
    Body lines become bullet points.
    """
    slides = []
    current = {"title":"Slide","bullets":[]}
    for ln in md.splitlines():
        if ln.startswith("## "):
            if current["bullets"] or current["title"] != "Slide":
                slides.append(current)
            current = {"title": ln[3:].strip(), "bullets":[]}
        elif ln.startswith("### "):
            current["bullets"].append(ln[4:].strip())
        elif ln.strip():
            current["bullets"].append(ln.strip())
    slides.append(current)
    return slides

def build_pptx(doc_type: str, uni: str, form: dict, content_md: str, template_path: str|None, out_path: str):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    if template_path and template_path.lower().endswith(".pptx"):
        prs = Presentation(template_path)
    else:
        prs = Presentation()

    slides = split_into_slides_from_markdown(content_md)

    # If first slide should be a title slide
    first = prs.slides.add_slide(prs.slide_layouts[0])
    title_shape = first.shapes.title
    subtitle = first.placeholders[1] if len(first.placeholders) > 1 else None
    title = form.get("title") or form.get("assignment_title") or "Presentation"
    title_shape.text = title
    if subtitle:
        subtitle.text = f"{form.get('student_name','')}  |  {form.get('course_code','')}"

    for sl in slides:
        layout = prs.slide_layouts[1]  # Title + Content
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = sl["title"] or "Slide"
        tf = slide.placeholders[1].text_frame
        tf.clear()
        for i, bullet in enumerate(sl["bullets"][:12]):  # limit bullets per slide
            p = tf.add_paragraph() if i>0 else tf.paragraphs[0]
            p.text = bullet
            p.level = 0

    prs.save(out_path)
