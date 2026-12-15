# 🌿 Leaf Disease Detection System

An AI-powered Leaf Disease Detection System that identifies plant leaf diseases using image analysis and provides disease information, symptoms, and treatment recommendations.

The project uses a **Streamlit frontend** and a **FastAPI backend**, integrated with Groq AI for image-based disease analysis.

## 🚀 Project Overview

The Leaf Disease Detection System helps users identify possible plant diseases by uploading leaf images through a web application.

The system processes the uploaded image, sends it to the backend for AI-powered analysis, and displays the detection results through an interactive interface.

### Key Features

- 🌱 **Leaf Image Upload:** Upload plant leaf images for disease detection.
- 🔍 **AI-Based Disease Detection:** Analyze leaf images using Groq AI.
- 📊 **Disease Identification:** Display the identified disease information.
- 💡 **Treatment Recommendations:** Provide possible treatment suggestions.
- 📋 **Symptom Analysis:** Display symptoms and possible causes.
- ⚡ **Interactive Interface:** Simple and user-friendly Streamlit application.
- 🔗 **REST API Integration:** FastAPI backend handles image processing and analysis.
- 🖥️ **Local Development:** Run the frontend and backend independently.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Frontend development |
| FastAPI | Backend API development |
| Groq API | AI-powered image analysis |
| Meta Llama Vision | Vision-language model |
| Pillow | Image processing |
| Uvicorn | Backend server |
| Git & GitHub | Version control |

## 🏗️ Project Architecture

The project follows a two-layer application architecture.

**1. Frontend – Streamlit**

- Provides the user interface.
- Allows users to upload leaf images.
- Displays image previews.
- Sends image requests to the backend.
- Displays disease analysis results.

**2. Backend – FastAPI**

- Receives uploaded image files.
- Processes image data.
- Calls the image analysis utility.
- Returns analysis results in JSON format.
- Handles API errors and exceptions.

**3. AI Integration**

- Uses Groq API for AI-powered image analysis.
- Uses a Llama Vision model to interpret leaf images.
- Generates disease information and treatment suggestions.

## 📁 Project Structure

```text
leaf-diseases-detect-main/
│
├── Leaf Disease/
│   ├── main.py
│   └── config.py
│
├── Media/
│   └── Sample leaf images
│
├── app.py
├── main.py
├── utils.py
├── test_api.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── vercel.json
```

**Important Files:**

- `main.py` – Streamlit frontend application.
- `app.py` – FastAPI backend application.
- `utils.py` – Image processing and analysis utility functions.
- `Leaf Disease/main.py` – Core AI disease detection logic.
- `Leaf Disease/config.py` – AI configuration.
- `test_api.py` – API testing.
- `requirements.txt` – Required Python packages.
- `.env` – Stores API credentials locally. This file should not be uploaded to GitHub.

## ⚙️ Installation and Setup

### Prerequisites

Before running the project, install:

- Python 3.8 or later.
- Visual Studio Code.
- Git.
- Groq API key.

Get your API key from:

https://console.groq.com/

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd leaf-diseases-detect-main
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the root project directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Add other configuration variables only if supported by your application.

**Security Note:** Never upload your actual `.env` file or API key to GitHub.

## ▶️ Running the Project

The application requires two terminals because the frontend and backend run independently.

### Terminal 1: Start the FastAPI Backend

Activate your virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Run the backend:

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Terminal 2: Start the Streamlit Frontend

Open a second terminal in VS Code.

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Start Streamlit:

```bash
streamlit run main.py
```

Frontend URL:

http://localhost:8501

### Application Workflow

1. Open the Streamlit application.
2. Upload a plant leaf image.
3. Preview the uploaded image.
4. Click the disease detection button.
5. The frontend sends the image to the FastAPI backend.
6. The backend processes the image using the AI analysis utility.
7. The application displays the analysis results.

## 📡 API Reference

### GET /

Checks whether the FastAPI backend is running.

**URL:**

```text
http://127.0.0.1:8000/
```

### POST /disease-detection-file

Accepts an uploaded image file for disease analysis.

**Request Type:**

```text
multipart/form-data
```

**Request Parameter:**

```text
file: Image file
```

**Example Response:**

The response depends on the analysis returned by the AI detection utility. It can include disease identification, symptoms, possible causes, and treatment recommendations.

## 🧪 Testing

### Test the Backend

Open:

http://127.0.0.1:8000/docs

Use the interactive API documentation to test the image upload endpoint.

### Test the Frontend

1. Open http://localhost:8501.
2. Upload a sample leaf image.
3. Click the detection button.
4. Verify the displayed analysis.

### Run the API Test Script

```bash
python test_api.py
```

## 🔐 Security

- Keep API keys inside environment variables.
- Do not upload `.env` to GitHub.
- Exclude virtual environments from version control.
- Do not expose API credentials in source code.
- Use secure environment variables when deploying the application.

## 🌐 Deployment

The project can be prepared for deployment using platforms such as:

- **Streamlit Community Cloud:** For deploying the Streamlit frontend.
- **Vercel:** For supported backend deployments.
- **Railway:** For hosting Python applications.

Deployment requires configuring the appropriate environment variables and ensuring that the frontend connects to the deployed backend URL instead of the local development URL.

## 🔮 Future Enhancements

- Support for additional plant species.
- Improved disease classification.
- Integration of a trained machine learning model.
- Disease history and report generation.
- Multilingual support for farmers.
- Improved mobile-friendly interface.
- Cloud-based application deployment.

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Commit your changes.
5. Push your branch.
6. Submit a Pull Request.

## 👨‍💻 Developer

**Project:** Leaf Disease Detection System

**Technologies:** Python, FastAPI, Streamlit, Groq API, Llama Vision.

## 📄 License

This project is licensed under the MIT License if the repository includes the corresponding MIT `LICENSE` file.

---

🌱 **Empowering Agriculture Through AI-Powered Plant Disease Detection.**
