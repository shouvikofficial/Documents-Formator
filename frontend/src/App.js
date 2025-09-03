import React, { useState } from "react";
import "./styles.css";
import TypePicker from "./components/TypePicker";
import FormatPicker from "./components/FormatPicker";
import DynamicForm from "./components/DynamicForm";
import PromptView from "./components/PromptView";
import PasteAndGenerate from "./components/PasteAndGenerate";
import { buildPrompt } from "./api";

export default function App() {
  const [docType, setDocType] = useState("assignment");
  const [uniFormat, setUniFormat] = useState("DIU");
  const [form, setForm] = useState({});
  const [prompt, setPrompt] = useState("");

  function setField(name, value) {
    setForm((prev) => ({ ...prev, [name]: value }));
  }

  async function handleBuildPrompt() {
    try {
      const payload = { doc_type: docType, uni_format: uniFormat, form };
      const p = await buildPrompt(payload);
      setPrompt(p);
    } catch (e) {
      console.error(e);
      alert("Backend not reachable. Is Flask running on port 5000?");
    }
  }

  const baseForm = { doc_type: docType, uni_format: uniFormat, ...form };

  return (
    <div className="container">
      <h1>University Documents Formatting</h1>

      <TypePicker value={docType} onChange={setDocType} />
      <FormatPicker value={uniFormat} onChange={setUniFormat} />
      <DynamicForm docType={docType} values={form} onChange={setField} />

      <div className="actions">
        <button onClick={handleBuildPrompt}>Create Prompt</button>
      </div>

      {prompt && <PromptView prompt={prompt} />}
      {prompt && <PasteAndGenerate baseForm={baseForm} />}
    </div>
  );
}
