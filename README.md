# Coach Guide AI Agent 🤖

A cloud-native AI agent built using the **Google Agent Development Kit (ADK)** and deployed on **Google Cloud Run**. This agent is designed to provide guided coaching experiences with persistent session management.

## 🚀 Technical Stack
* **Core Logic:** Python 3.11+
* **Framework:** Google ADK (Agent Development Kit) v1.14.0
* **Deployment:** Google Cloud Run
* **Database:** Google Cloud Datastore (for session persistence)
* **Logging:** Google Cloud Logging

## ✨ Key Features
* **Sequential Reasoning:** Utilizes `SequentialAgent` logic to handle complex, multi-step coaching interactions.
* **Session Persistence:** Automatically saves and retrieves user state using high-performance NoSQL storage.
* **Cloud Native:** Fully containerized and scalable architecture.

## 🛠️ Installation & Setup
1.  **Environment Setup:**
    ```bash
    uv venv
    source .env/bin/activate
    uv pip install -r requirements.txt
    ```
2.  **Deployment:**
    The agent is deployed via the ADK CLI:
    ```bash
    adk deploy cloud_run --service_name=coach --with_ui
    ```
    https://coach-1028185858494.us-central1.run.app/dev-ui/?app=coach_guide_agent&session=7a1095a4-9144-4f42-9570-5a1e000b581a

## 📝 Project Structure
* `agent.py`: Contains the primary agent logic and `SequentialAgent` implementation.
* `requirements.txt`: Defines the specific `google-adk==1.14.0` version for stable deployment.
* `.env`: Manages environment variables and model configurations.

## 🎓 APAC Gen AI Academy
Submitted as part of the **Gen AI Academy APAC Edition** certification program.
