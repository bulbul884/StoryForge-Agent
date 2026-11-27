# 🌐 StoryForge Agent – AI-Powered YouTube Content Creation

StoryForge Agent is an AI-powered application that helps users research topics and generate engaging video scripts for YouTube Shorts and other short-form video content.

## 🚀 Features

- Search for the latest information on any topic.
- Generate AI-powered video scripts.
- Download generated scripts as text files.
- Use MCP (Model Context Protocol) to connect the AI application with external tools.
- Simple and interactive Streamlit interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Tavily Search API
- Model Context Protocol (MCP)

## 🏗️ Architecture

The project uses an MCP Client–Server architecture.

1. Streamlit provides the user interface.
2. MCP Client sends requests to the MCP Server.
3. MCP Server provides two tools:
   - `get_latest_info_mcp` – searches for recent information using Tavily.
   - `get_video_script_mcp` – generates a video script using Gemini and research information.
4. Results are displayed in the Streamlit application.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API keys

Create a `.env` file in the main project folder:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your actual `.env` file to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
Youtube content creation agent/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── YouTube Content Creation Agent/
    └── YouTube Content Creation StoryForge Agent/
        └── mcp_server.py
```

## 🎯 Project Objective

The objective of StoryForge Agent is to simplify content research and video script creation using Generative AI, web search, and MCP-based tool integration.

## 👩‍💻 Developed With

Python, Generative AI, and Model Context Protocol.