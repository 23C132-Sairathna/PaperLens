import React from 'react';
import { FiDownload, FiShare2, FiCopy } from 'react-icons/fi';

export default function ResultsHeader({ data, onExport, onExportPDF }) {
  const copyToClipboard = () => {
    const text = `Title: ${data.title || 'Unknown'}
Abstract: ${data.abstract}
Problem: ${data.problem_statement}
Methodology: ${data.methodology}
Novelty: ${data.novelty}`;
    navigator.clipboard.writeText(text);
    alert('Copied to clipboard!');
  };

  return (
    <div className="bg-gradient-to-r from-blue-600 to-blue-800 text-white rounded-lg p-6 mb-6">
      <div className="flex flex-col gap-4">
        <div>
          <h2 className="text-3xl font-bold mb-2">{data.title || 'Research Paper Analysis'}</h2>
          <p className="text-blue-100">Processing time: {data.processing_time || 'N/A'}s</p>
        </div>
        <div className="flex flex-wrap gap-3">
          <button
            onClick={copyToClipboard}
            className="flex items-center gap-2 bg-white/20 hover:bg-white/30 px-4 py-2 rounded-lg transition font-semibold"
          >
            <FiCopy className="w-4 h-4" />
            Copy
          </button>
          <button
            onClick={onExport}
            className="flex items-center gap-2 bg-white/20 hover:bg-white/30 px-4 py-2 rounded-lg transition font-semibold"
          >
            <FiDownload className="w-4 h-4" />
            Export as TXT
          </button>
          <button
            onClick={onExportPDF}
            className="flex items-center gap-2 bg-white/20 hover:bg-white/30 px-4 py-2 rounded-lg transition font-semibold"
          >
            <FiDownload className="w-4 h-4" />
            Export as PDF
          </button>
        </div>
      </div>
    </div>
  );
}
