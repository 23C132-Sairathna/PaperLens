import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // 2 minutes timeout for large files
});

export const uploadAndAnalyzePaper = async (file, explanationLevel = 'intermediate') => {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('explanation_level', explanationLevel);

  const response = await api.post('/paper/upload-and-analyze', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

export const uploadPaper = async (file) => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await api.post('/paper/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

export const analyzePaper = async (filePath, explanationLevel = 'intermediate') => {
  const response = await api.post('/paper/analyze', null, {
    params: {
      file_path: filePath,
      explanation_level: explanationLevel,
    },
  });

  return response.data;
};

export const healthCheck = async () => {
  const response = await api.get('/health');
  return response.data;
};

export const exportPDF = async (analysisData) => {
  const response = await api.post('/paper/export-pdf', analysisData, {
    responseType: 'blob',
  });
  
  // Create a download link
  const url = window.URL.createObjectURL(response.data);
  const link = document.createElement('a');
  link.href = url;
  link.setAttribute('download', 'analysis_report.pdf');
  document.body.appendChild(link);
  link.click();
  link.parentNode.removeChild(link);
  window.URL.revokeObjectURL(url);
};

export const exportTXT = async (analysisData) => {
  const response = await api.post('/paper/export-txt', analysisData, {
    responseType: 'blob',
  });
  
  // Create a download link
  const url = window.URL.createObjectURL(response.data);
  const link = document.createElement('a');
  link.href = url;
  link.setAttribute('download', 'analysis_report.txt');
  document.body.appendChild(link);
  link.click();
  link.parentNode.removeChild(link);
  window.URL.revokeObjectURL(url);
};

export default api;
