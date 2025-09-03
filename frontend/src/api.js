import axios from "axios";

// force localhost to avoid mismatch between 127.0.0.1 vs localhost
const BASE = process.env.REACT_APP_API || "http://localhost:5000";

export async function buildPrompt(payload) {
  const { data } = await axios.post(`${BASE}/api/prompt`, payload);
  return data.prompt;
}

export async function generateFile(form, outFormat = "docx") {
  const fd = new FormData();
  Object.entries(form).forEach(([k, v]) => {
    if (v !== undefined && v !== null) fd.append(k, v);
  });

  const { data, headers } = await axios.post(
    `${BASE}/api/generate?out_format=${outFormat}`,
    fd,
    { responseType: "blob" }
  );

  const blob = new Blob([data], { type: headers["content-type"] || "application/octet-stream" });
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download =
    headers["content-disposition"]?.split("filename=")[1]?.replace(/"/g, "") ||
    `document.${outFormat}`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  window.URL.revokeObjectURL(url);
}
