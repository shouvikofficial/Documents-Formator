import io
import os
import json
from datetime import datetime
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS

from generators.prompt_builder import build_prompt
from generators.docx_generator import build_docx
from generators.pptx_generator import build_pptx
from generators.pdf_generator import build_pdf_from_docx_or_text

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TPL_DIR = os.path.join(BASE_DIR, "templates_docs")
OUT_DIR = os.path.join(BASE_DIR, "out")
os.makedirs(OUT_DIR, exist_ok=True)

# --- Health check
@app.get("/api/health")
def health():
    return {"ok": True, "time": datetime.utcnow().isoformat()}

# --- Build GPT prompt
@app.post("/api/prompt")
def api_prompt():
    data = request.get_json(force=True, silent=True) or {}
    doc_type  = data.get("doc_type", "assignment")
    uni       = data.get("uni_format", "DIU")
    form      = data.get("form", {})
    prompt = build_prompt(doc_type, uni, form)
    return jsonify({"prompt": prompt})

# --- Generate file
@app.post("/api/generate")
def api_generate():
    out_format = request.args.get("out_format", "docx").lower()
    form = dict(request.form)

    content_text_str = form.get("content_text", "").strip()
    if not content_text_str:
        return jsonify({"error": "content_text is required (paste GPT output)."}), 400

    # Convert content_text from JSON string to dictionary
    try:
        content_text = json.loads(content_text_str)
        # If it's not a dict, wrap in default chapter
        if not isinstance(content_text, dict):
            content_text = {"Chapter 1": {"Section 1": [content_text_str]}}
    except json.JSONDecodeError:
        # If plain text, wrap in default chapter
        content_text = {"Chapter 1": {"Section 1": [content_text_str]}}

    doc_type  = form.get("doc_type", "assignment")
    uni       = form.get("uni_format", "DIU")

    template_map = {
        ("assignment","DIU"): os.path.join(TPL_DIR, "assignment_DIU.docx"),
        ("lab","DIU"): os.path.join(TPL_DIR, "lab_DIU.docx"),
        ("presentation","DIU"): os.path.join(TPL_DIR, "presentation_DIU.pptx"),
    }
    template_path = template_map.get((doc_type, uni))
    if template_path and not os.path.exists(template_path):
        template_path = None

    title = form.get("title") or form.get("assignment_title") or "document"
    safe = "".join(c for c in title if c.isalnum() or c in (" ","-","_")).rstrip() or "document"
    out_base = f"{safe}_{doc_type}_{uni}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    # DOCX
    if out_format == "docx":
        out_path = os.path.join(OUT_DIR, f"{out_base}.docx")
        build_docx(doc_type, uni, form, content_text, template_path, out_path)
        return send_file(out_path, as_attachment=True, download_name=os.path.basename(out_path))

    # PPTX
    if out_format == "pptx":
        out_path = os.path.join(OUT_DIR, f"{out_base}.pptx")
        build_pptx(doc_type, uni, form, content_text, template_path, out_path)
        return send_file(out_path, as_attachment=True, download_name=os.path.basename(out_path))

    # PDF
    if out_format == "pdf":
        docx_tmp = os.path.join(OUT_DIR, f"{out_base}.docx")
        build_docx(doc_type, uni, form, content_text, template_path, docx_tmp)
        pdf_path = os.path.join(OUT_DIR, f"{out_base}.pdf")
        build_pdf_from_docx_or_text(docx_tmp, content_text, pdf_path)
        return send_file(pdf_path, as_attachment=True, download_name=os.path.basename(pdf_path))

    return jsonify({"error": f"Unsupported out_format: {out_format}"}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
