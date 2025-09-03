def build_prompt(doc_type: str, uni: str, form: dict) -> str:
    """
    Creates a manual prompt for GPT to generate Markdown content
    with a fixed numbered assignment structure suitable for DIU.
    """
    # Common fields
    student = form.get("student_name", "Student Name")
    student_id = form.get("student_id", "")
    course_code = form.get("course_code", "")
    course_title = form.get("course_title", "")
    title = form.get("title") or form.get("assignment_title") or "Untitled"
    topic = form.get("topic_name", "")
    bullets = form.get("bullets", "")  # optional bullet points from the student

    # Detailed assignment structure for assignments
    if doc_type.lower() == "assignment":
        sections_md = """
1 Introduction
1.1 Introduction
1.2 Motivation
1.3 Objectives
1.4 Feasibility Study
1.5 Gap Analysis
1.6 Project Outcome
2 Proposed Methodology/Architecture
2.1 Requirement Analysis & Design Specification
2.1.1 Overview
2.1.2 Proposed Methodology/ System Design
2.1.3 UI Design
2.2 Overall Project Plan
3 Implementation and Results
3.1 Implementation
3.2 Performance Analysis
3.3 Results and Discussion
4 Engineering Standards and Mapping
4.1 Impact on Society, Environment and Sustainability
4.1.1 Impact on Life
4.1.2 Impact on Society & Environment
4.1.3 Ethical Aspects
4.1.4 Sustainability Plan
4.2 Project Management and Team Work
4.3 Complex Engineering Problem
4.3.1 Mapping of Program Outcome
4.3.2 Complex Problem Solving
4.3.3 Engineering Activities
5 Conclusion
5.1 Summary
5.2 Limitation
5.3 Future Work
References
""".strip()
    elif doc_type.lower() == "lab":
        sections_md = "\n".join([
            "## Introduction", "## Objective", "## Theory", "## Methodology",
            "## Experiment/Implementation", "## Results", "## Analysis", "## Conclusion"
        ])
    elif doc_type.lower() == "presentation":
        sections_md = "\n".join([
            "## Title Slide", "## Agenda", "## Key Points", "## Details",
            "## Case Study / Example", "## Conclusion"
        ])
    else:
        sections_md = "## Introduction\n## Body\n## Conclusion"

    # Construct the prompt
    prompt = f"""
Act as a helpful academic writing assistant.

Write a well-structured **{doc_type}** for **{uni}** with title **"{title}"**.
Student: {student} {f"({student_id})" if student_id else ""}. Course: {course_code} {course_title}.
{"Topic: " + topic if topic else ""}

If useful, incorporate these bullet points exactly and expand them into complete paragraphs:
{bullets if bullets else "- (student provided no bullet points)"}

REQUIREMENTS:
- Output **valid Markdown** ONLY.
- Use numbered headings exactly as outlined above for assignments.
- Use `##` for subsections if necessary (e.g., 1.1, 1.2).
- Keep language formal, concise, and original (avoid plagiarism).
- Include formulas or code blocks where appropriate (Markdown fences).
- End with a **References** section as a **numbered list** (at least 3 credible sources).
- Do NOT include a cover page or metadata; just the content sections.

SECTIONS TO INCLUDE:
{sections_md}

## References
(Provide a numbered list of references)
""".strip()

    return prompt
