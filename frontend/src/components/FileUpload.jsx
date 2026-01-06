import React from 'react';
import { FiUpload } from 'react-icons/fi';

export default function FileUpload({ onFileSelect, isLoading }) {
  const [dragActive, setDragActive] = React.useState(false);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const file = e.dataTransfer.files[0];
      if (file.type === 'application/pdf') {
        onFileSelect(file);
      } else {
        alert('Please drop a PDF file');
      }
    }
  };

  const handleChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      if (file.type === 'application/pdf') {
        onFileSelect(file);
      } else {
        alert('Please select a PDF file');
      }
    }
  };

  return (
    <div
      className={`w-full border-2 border-dashed rounded-lg p-12 text-center transition ${
        dragActive
          ? 'border-blue-500 bg-blue-50'
          : 'border-gray-300 hover:border-gray-400'
      } ${isLoading ? 'opacity-50 cursor-not-allowed' : 'cursor-pointer'}`}
      onDragEnter={handleDrag}
      onDragLeave={handleDrag}
      onDragOver={handleDrag}
      onDrop={handleDrop}
    >
      <input
        type="file"
        accept=".pdf"
        onChange={handleChange}
        disabled={isLoading}
        style={{ display: 'none' }}
        id="file-input"
      />
      <label htmlFor="file-input" className="cursor-pointer">
        <div className="flex flex-col items-center gap-3">
          <FiUpload className="w-12 h-12 text-blue-500" />
          <div>
            <p className="text-xl font-semibold text-gray-800">
              {isLoading ? 'Processing...' : 'Drop your PDF here'}
            </p>
            <p className="text-gray-600 mt-1">or click to select a file</p>
          </div>
          <p className="text-sm text-gray-500 mt-2">
            Supported format: PDF (Max 50MB)
          </p>
        </div>
      </label>
    </div>
  );
}
