import React, { useState } from "react";
import { generateFile } from "../api";

export default function PasteAndGenerate({ baseForm }) {
  const [content, setContent] = useState("");
  const [format, setFormat] = useState("docx");

  const go = async () => {
    if (!content.trim()) {
      alert("Paste GPT output first.");
      return;
    }
    await generateFile({ ...baseForm, content_text: content }, format);
  };

  return (
    <div>
      <h3>Paste GPT Output</h3>
      <div className="field">
        <label>GPT Content (Markdown with ## headings)</label>
        <textarea
          rows={12}
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder="Paste the generated content here..."
        />
      </div>
      <div className="row">
        <div className="field">
          <label>Download Format</label>
          <select value={format} onChange={(e) => setFormat(e.target.value)}>
            <option value="docx">DOCX</option>
            <option value="pdf">PDF</option>
            <option value="pptx">PPTX</option>
          </select>
        </div>
      </div>
      <div className="actions">
        <button onClick={go}>Generate & Download</button>
      </div>
    </div>
  );
}
