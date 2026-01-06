import React from 'react';

export default function ExplanationLevelSelector({ value, onChange }) {
  return (
    <div className="flex flex-col gap-2">
      <label htmlFor="explanation-level" className="font-semibold text-gray-700">
        Explanation Level
      </label>
      <select
        id="explanation-level"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className="px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
      >
        <option value="beginner">Beginner (Explain Like I'm 15)</option>
        <option value="intermediate">Intermediate (Standard Technical)</option>
        <option value="advanced">Advanced (Research-Level)</option>
      </select>
      <p className="text-sm text-gray-500">
        Choose how you'd like the paper explained
      </p>
    </div>
  );
}
