import React from "react";

export default function PromptView({ prompt }) {
  const copy = async () => {
    await navigator.clipboard.writeText(prompt);
    alert("Prompt copied. Paste it into GPT, then copy the result back here.");
  };

  return (
    <div>
      <h3>Your GPT Prompt</h3>
      <pre className="prompt">{prompt}</pre>
      <div className="actions">
        <button onClick={copy}>Copy Prompt</button>
      </div>
    </div>
  );
}
