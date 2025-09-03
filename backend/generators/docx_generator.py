import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# ---------------------- Table Border Helpers ---------------------- #
def set_cell_border(cell):
    """Apply border to a single cell"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn('w:tcBorders'))
    if tcBorders is None:
        tcBorders = OxmlElement('w:tcBorders')
        tcPr.append(tcBorders)
    for border_name in ['top', 'left', 'bottom', 'right']:
        element = tcBorders.find(qn(f'w:{border_name}'))
        if element is None:
            element = OxmlElement(f'w:{border_name}')
            tcBorders.append(element)
        element.set(qn('w:val'), 'single')
        element.set(qn('w:sz'), '4')
        element.set(qn('w:space'), '0')
        element.set(qn('w:color'), '000000')

def set_table_border(table):
    """Apply borders to all cells in a table"""
    for row in table.rows:
        for cell in row.cells:
            set_cell_border(cell)

# ---------------------- Cover Page ---------------------- #
def add_cover_page(doc: Document, form: dict, students: list, uni: str):
    # Title
    p = doc.add_paragraph()
    run = p.add_run(form.get("title", "{{TITLE}}"))
    run.bold = True
    run.font.size = Pt(28)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()

    # Submitted By
    p = doc.add_paragraph("Submitted By", style="Heading 2")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Student table
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Student Name"
    hdr_cells[1].text = "Student ID"
    for student in students:
        row_cells = table.add_row().cells
        row_cells[0].text = student.get("name", "{{STUDENT_NAME}}")
        row_cells[1].text = student.get("id", "{{STUDENT_ID}}")
    set_table_border(table)
    doc.add_paragraph()

    # Mini Lab Report description
    p = doc.add_paragraph(
        "MINI LAB PROJECT REPORT\n"
        f"This Report Presented in Partial Fulfillment of the course "
        f"{form.get('course_code','{{COURSE_CODE}}')}: {form.get('course_title','{{COURSE_TITLE}}')} "
        "in the Computer Science and Engineering Department"
    )
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.size = Pt(12)
    doc.add_paragraph()

    # University and date
    p = doc.add_paragraph(
        f"{uni}\nDhaka, Bangladesh\n{form.get('submission_date','{{SUBMISSION_DATE}}')}"
    )
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].font.size = Pt(12)
    doc.add_page_break()

# ---------------------- Declaration Page ---------------------- #
def add_declaration_page(doc: Document, form: dict, students: list):
    p = doc.add_paragraph("DECLARATION", style="Heading 1")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph(
        f"We hereby declare that this lab project has been done by us under the supervision of "
        f"{form.get('instructor_name','{{INSTRUCTOR_NAME}}')}, "
        f"{form.get('designation','{{DESIGNATION}}')}, "
        "Department of Computer Science and Engineering, Daffodil International University. "
        "We also declare that neither this project nor any part of this project has been submitted elsewhere as lab projects."
    )

    doc.add_paragraph(
        f"Submitted To:\n"
        f"{form.get('instructor_name','{{INSTRUCTOR_NAME}}')}\n"
        f"{form.get('designation','{{DESIGNATION}}')}\n"
        "Department of Computer Science and Engineering\n"
        "Daffodil International University"
    )

    doc.add_paragraph("Submitted By", style="Heading 2")
    for student in students:
        doc.add_paragraph(
            f"{student.get('name','{{STUDENT_NAME}}')} {student.get('id','{{STUDENT_ID}}')}:\n"
            "Dept. of CSE, DIU"
        )
    doc.add_page_break()

# ---------------------- Table of Contents ---------------------- #
def add_table_of_contents(doc: Document):
    doc.add_heading("Table of Contents", level=1)
    toc_lines = [
        ("Declaration", "i"),
        ("Course & Program Outcome", "ii"),
        ("1 Introduction", "1"),
        ("1.1 Introduction", "1"),
        ("1.2 Motivation", "1"),
        ("1.3 Objectives", "1"),
        ("1.4 Feasibility Study", "1"),
        ("1.5 Gap Analysis", "1"),
        ("1.6 Project Outcome", "1"),
        ("2 Proposed Methodology/Architecture", "2"),
        ("2.1 Requirement Analysis & Design Specification", "2"),
        ("2.1.1 Overview", "2"),
        ("2.1.2 Proposed Methodology/ System Design", "2"),
        ("2.1.3 UI Design", "2"),
        ("2.2 Overall Project Plan", "2"),
        ("3 Implementation and Results", "3"),
        ("3.1 Implementation", "3"),
        ("3.2 Performance Analysis", "3"),
        ("3.3 Results and Discussion", "3"),
        ("4 Engineering Standards and Mapping", "4"),
        ("4.1 Impact on Society, Environment and Sustainability", "4"),
        ("4.1.1 Impact on Life", "4"),
        ("4.1.2 Impact on Society & Environment", "4"),
        ("4.1.3 Ethical Aspects", "4"),
        ("4.1.4 Sustainability Plan", "4"),
        ("4.2 Project Management and Team Work", "4"),
        ("4.3 Complex Engineering Problem", "4"),
        ("4.3.1 Mapping of Program Outcome", "4"),
        ("4.3.2 Complex Problem Solving", "4"),
        ("4.3.3 Engineering Activities", "5"),
        ("5 Conclusion", "6"),
        ("5.1 Summary", "6"),
        ("5.2 Limitation", "6"),
        ("5.3 Future Work", "6"),
        ("References", "6")
    ]
    for title, page in toc_lines:
        p = doc.add_paragraph()
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Inches(6), alignment=WD_TAB_ALIGNMENT.RIGHT, leader=WD_TAB_LEADER.DOTS)
        run = p.add_run(f"{title}\t{page}")
        run.font.size = Pt(12)
    doc.add_page_break()

# ---------------------- Chapters ---------------------- #
def add_chapter(doc: Document, chapter_title: str, sections: dict):
    doc.add_heading(chapter_title, level=1)
    for sec_title, sec_content in sections.items():
        doc.add_heading(sec_title, level=2)
        for para in sec_content:
            doc.add_paragraph(para, style="Normal")

# ---------------------- Tables ---------------------- #
def add_table(doc: Document, headers: list, rows: list, title: str = None):
    if title:
        doc.add_paragraph(title, style="Heading 2")
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, header in enumerate(headers):
        table.cell(0, i).text = header
    for row in rows:
        row_cells = table.add_row().cells
        for i, val in enumerate(row):
            row_cells[i].text = str(val)
    set_table_border(table)
    doc.add_paragraph()

# ---------------------- Build DOCX ---------------------- #
def build_docx(doc_type, uni, form, content_text, template_path=None, out_path="output/Heart_Disease_Prediction.docx"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    doc = Document()

    students = form.get("students", [])
    if "student_name" in form and "student_id" in form:
        students = [{"name": form["student_name"], "id": form["student_id"]}]

    add_cover_page(doc, form, students, uni)
    add_declaration_page(doc, form, students)
    add_table_of_contents(doc)

    for chap_title, sections in content_text.items():
        add_chapter(doc, chap_title, sections)

    # Course Outcome Table
    co_headers = ["CO’s", "Statements"]
    co_rows = [
        ["CO1", "Define and Relate classes, objects, members of the class, and relationships"],
        ["CO2", "Formulate knowledge of object-oriented programming and Java in problem solving"],
        ["CO3", "Analyze UML models to Present a specific problem"],
        ["CO4", "Develop solutions for real-world complex problems"]
    ]
    add_table(doc, co_headers, co_rows, title="Table 1: Course Outcome Statements")

    # EP Table
    ep_headers = ["EP1", "EP2", "EP3"]
    ep_rows = [["Dept of Knowledge", "Range of Conflicting Requirements", "Depth of Analysis"]]
    add_table(doc, ep_headers, ep_rows, title="Table 4.2: Mapping with complex problem solving")

    # References
    doc.add_heading("References", level=1)
    for ref in form.get("references", []):
        doc.add_paragraph(ref, style="Normal")

    # Save
    doc.save(out_path)
    print(f"DOCX generated successfully at: {out_path}")
