# ADK Summarizer Agent | Google Skills Lab

A production-ready AI agent built using the **Google Agent Development Kit (ADK)** and **Gemini 1.5 Flash**. This agent is designed for serverless deployment on **Google Cloud Run**.

## 🎯 Primary Goal
Move from a local prototype to a scalable, serverless AI agent that performs a single task: **Text Summarization**.

## 🏛️ Project Structure
- `summarizer_agent/`: Core agent package.
  - `agent.py`: Agent definition using ADK.
- `requirements.txt`: Python dependencies.
- `.env`: Environment variables (API Keys).

## 🚀 How to Run Locally

1.  **Install Dependencies**:
    ```bash
    py -m pip install -r requirements.txt
    ```
2.  **Set Environment Variables**:
    Create a `.env` file with:
    ```
    GOOGLE_API_KEY=your_gemini_api_key
    ```
3.  **Run the Agent**:
    ```bash
    py -m google.adk run summarizer_agent
    ```

## ☁️ Deployment to Cloud Run

The Google ADK provides a built-in command for seamless Cloud Run deployment.

### Prerequisites
1.  **Google Cloud Project**: Ensure billing is enabled.
2.  **Enable APIs**:
    - Cloud Run API
    - Vertex AI API
    - Artifact Registry API
    - Cloud Build API
3.  **Authentication**:
    ```bash
    gcloud auth login
    gcloud config set project [YOUR_PROJECT_ID]
    ```

### Deploy Command
Run the following command from the root directory:
```bash
adk deploy cloud_run --agent summarizer_agent --region us-central1
```

## 🛠️ Tech Stack
- **Framework**: Google Agent Development Kit (ADK)
- **Model**: Gemini 1.5 Flash
- **Language**: Python 3.14+
- **Platform**: Google Cloud Run
