# PaperLens - Complete Deployment Guide

## 📋 Project Overview
PaperLens is an AI-powered web application that helps students, researchers, and beginners quickly understand complex research papers by extracting, summarizing, and explaining PDF content using AI.

## 🗂️ Project Structure

```
PaperLens/
├── backend/
│   ├── app/
│   │   ├── models/          # Pydantic models for requests/responses
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic (LLM, PDF analysis)
│   │   ├── utils/           # Helper utilities (PDF extraction, text processing)
│   │   ├── __init__.py      # FastAPI app initialization
│   │   └── config.py        # Configuration settings
│   ├── uploads/             # Uploaded PDF files storage
│   ├── main.py              # Entry point
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
│
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── services/        # API client
│   │   ├── App.jsx          # Main app component
│   │   ├── main.jsx         # Entry point
│   │   └── index.css        # Global styles
│   ├── index.html           # HTML template
│   ├── package.json         # npm dependencies
│   ├── vite.config.js       # Vite configuration
│   ├── tailwind.config.js   # Tailwind configuration
│   └── .env.example         # Environment variables template
│
└── README.md                # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or yarn
- OpenAI API key or Gemini API key

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file:**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

5. **Run the server:**
   ```bash
   python main.py
   # or
   uvicorn app:app --reload --port 8000
   ```

   The API will be available at `http://localhost:8000`
   API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Create .env file:**
   ```bash
   cp .env.example .env
   # Edit if backend URL is different
   ```

4. **Run development server:**
   ```bash
   npm run dev
   ```

   The app will be available at `http://localhost:5173`

## 🔧 Configuration

### Backend Environment Variables (.env)

```env
# API Keys
OPENAI_API_KEY=your_openai_key
GEMINI_API_KEY=your_gemini_key
LLM_MODEL=gpt-3.5-turbo

# Server
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
ENVIRONMENT=development

# File Upload
MAX_FILE_SIZE=50000000
UPLOAD_FOLDER=uploads
ALLOWED_EXTENSIONS=pdf

# CORS
FRONTEND_URL=http://localhost:5173
```

### Frontend Environment Variables (.env)

```env
REACT_APP_API_URL=http://localhost:8000/api
```

## 📚 API Endpoints

### 1. Health Check
- **GET** `/api/health`
- Verify API is running

### 2. Upload Paper
- **POST** `/api/paper/upload`
- Upload a PDF file
- Returns: file path and size

### 3. Analyze Paper
- **POST** `/api/paper/analyze`
- Analyze previously uploaded paper
- Parameters: `file_path`, `explanation_level`

### 4. Upload and Analyze
- **POST** `/api/paper/upload-and-analyze`
- Upload and immediately analyze in one request
- Parameters: `file` (form data), `explanation_level`

## 🎯 Features

### Backend Features
- ✅ PDF text extraction (PyMuPDF & pdfplumber)
- ✅ Text cleaning and preprocessing
- ✅ Section extraction (Abstract, Methodology, Results, etc.)
- ✅ AI-powered analysis using OpenAI GPT or Google Gemini
- ✅ Reference extraction
- ✅ Structured JSON responses
- ✅ Error handling and validation
- ✅ CORS enabled for frontend communication

### Frontend Features
- ✅ Drag-and-drop file upload
- ✅ Multiple explanation levels (Beginner, Intermediate, Advanced)
- ✅ Expandable result sections
- ✅ Copy to clipboard functionality
- ✅ Export results as text file
- ✅ Loading states and error messages
- ✅ Responsive design with Tailwind CSS
- ✅ Real-time status updates

## 📊 Analysis Output

The system provides comprehensive analysis including:

1. **Abstract** - Concise summary of the paper
2. **Problem Statement** - The core problem addressed
3. **Methodology** - How the research was conducted
4. **Results & Findings** - Main outcomes and discoveries
5. **Key Contributions** - Novel contributions to the field
6. **Limitations** - Study limitations and future work
7. **Novelty Assessment** - How novel is the research
8. **Simplified Explanation** - Easy-to-understand version
9. **References** - Extracted citations

## 🔐 Security Considerations

1. **API Key Management:**
   - Never commit .env files to version control
   - Use environment variables for sensitive data
   - Rotate API keys regularly

2. **File Upload:**
   - Validate file types (PDF only)
   - Implement file size limits
   - Scan uploaded files for malware in production
   - Store in secure location

3. **CORS:**
   - Configure allowed origins based on deployment
   - Restrict in production environment

## 📦 Deployment

### Backend Deployment Options
- **Render** (recommended for simplicity)
- **Railway**
- **AWS EC2** or **Heroku**
- **Azure App Service**

### Frontend Deployment Options
- **Vercel** (recommended for Next.js-like optimization)
- **Netlify**
- **GitHub Pages**
- **AWS S3 + CloudFront**

### Deployment Steps

1. **Backend:**
   ```bash
   # Build and push to deployment platform
   git push origin main
   # Configure environment variables in platform
   # Deploy
   ```

2. **Frontend:**
   ```bash
   npm run build
   # Upload dist folder to hosting service
   ```

## 🐛 Troubleshooting

### PDF Extraction Issues
- Ensure PDF is not corrupted
- Try alternative extraction method (switch between PyMuPDF and pdfplumber)
- Check file permissions

### API Connection Issues
- Verify backend is running
- Check CORS configuration
- Ensure correct API URL in frontend

### LLM Analysis Errors
- Verify API keys are valid
- Check API rate limits
- Ensure sufficient API credits

### Memory Issues
- Limit PDF file size
- Process large files in chunks
- Implement queue system for multiple uploads

## 📈 Performance Optimization

1. **Text Chunking:**
   - Process large texts in chunks to avoid API limits
   - Implement sliding window for context

2. **Caching:**
   - Cache API responses for identical PDFs
   - Implement Redis for production

3. **Async Processing:**
   - Use async/await for I/O operations
   - Implement task queues for heavy processing

4. **Frontend:**
   - Code splitting with Vite
   - Lazy load components
   - Optimize images

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📝 License

This project is open source and available under the MIT License.

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation at `/api/docs`
3. Check frontend console for errors

## 🎓 Use Cases

- **Students:** Quickly understand research papers for assignments
- **Researchers:** Literature review and paper summarization
- **Professors:** Course preparation and paper explanation
- **Industry:** Research and development optimization

## 🚀 Future Enhancements

- Multi-language support
- Paper comparison features
- Citation tracking
- User accounts and history
- Advanced filtering and search
- Batch paper processing
- Integration with academic databases
- Mobile app (React Native)

---

**Last Updated:** January 2025
**Version:** 1.0.0
