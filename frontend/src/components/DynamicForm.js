import React from "react";

const FIELDS = {
  common: [
    { name: "student_name", label: "Student Name" },
    { name: "student_id", label: "Student ID" },
    { name: "course_code", label: "Course Code" },
    { name: "course_title", label: "Course Title" },
    { name: "instructor_name", label: "Submitted To (Instructor Name)" },
    { name: "designation", label: "Instructor Designation" },
    { name: "department", label: "Department", placeholder: "Department Of CSE" },
    { name: "university", label: "University", placeholder: "Daffodil International University" },
    { name: "submission_date", label: "Submission Date", type: "date" }
  ],
  assignment: [
    { name: "title", label: "Assignment Title" },
    { name: "bullets", label: "Key Bullet Points (one per line)", type: "textarea" }
  ],
  lab: [
    { name: "topic_name", label: "Lab Topic Name", placeholder: "Simple Linear Regression" },
    { name: "title", label: "Lab Report Title (optional)" },
    { name: "bullets", label: "Key Observations / Steps (one per line)", type: "textarea" }
  ],
  presentation: [
    { name: "title", label: "Presentation Title" },
    { name: "bullets", label: "Main Points (one per line)", type: "textarea" }
  ],
  project: [
    { name: "title", label: "Project Title" },
    { name: "bullets", label: "Section Highlights (one per line)", type: "textarea" }
  ]
};

export default function DynamicForm({ docType, values, onChange }) {
  const list = [...FIELDS.common, ...(FIELDS[docType] || [])];

  return (
    <div className="row">
      {list.map((f) => (
        <div key={f.name} className="field">
          <label>{f.label}</label>
          {f.type === "textarea" ? (
            <textarea
              rows={5}
              placeholder={f.placeholder || ""}
              value={values[f.name] || ""}
              onChange={(e) => onChange(f.name, e.target.value)}
            />
          ) : (
            <input
              type={f.type || "text"}
              placeholder={f.placeholder || ""}
              value={values[f.name] || ""}
              onChange={(e) => onChange(f.name, e.target.value)}
            />
          )}
        </div>
      ))}
    </div>
  );
}
