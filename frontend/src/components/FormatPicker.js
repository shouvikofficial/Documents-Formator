import React from "react";

export default function FormatPicker({ value, onChange }) {
  return (
    <div className="row">
      <div className="field">
        <label>University Format</label>
        <select value={value} onChange={(e) => onChange(e.target.value)}>
          <option value="DIU">Daffodil International University (DIU)</option>
          <option value="Generic">Generic</option>
        </select>
      </div>
    </div>
  );
}
