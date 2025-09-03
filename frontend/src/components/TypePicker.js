import React from "react";

export default function TypePicker({ value, onChange }) {
  return (
    <div className="row">
      <div className="field">
        <label>Document Type</label>
        <select value={value} onChange={(e) => onChange(e.target.value)}>
          <option value="assignment">Assignment</option>
          <option value="lab">Lab Report</option>
          <option value="presentation">Presentation</option>
          <option value="project">Project Report</option>
        </select>
      </div>
    </div>
  );
}
