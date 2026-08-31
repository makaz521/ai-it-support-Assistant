\# AI IT Support Assistant



An AI-powered IT support assistant that combines \*\*Retrieval-Augmented Generation (RAG)\*\* with a local IT knowledge base to provide concise, professional troubleshooting guidance.



\## Features



\* AI-powered IT support responses

\* Retrieval-Augmented Generation (RAG)

\* Local IT support knowledge base

\* Semantic-style knowledge retrieval

\* Hugging Face Inference API integration

\* FastAPI REST API

\* Interactive web interface

\* Source/document tracking

\* Security-aware responses for sensitive IT actions

\* Environment-variable based API token management



\## Architecture



```text

User

&#x20; │

&#x20; ▼

Web Interface

&#x20; │

&#x20; ▼

FastAPI /ask endpoint

&#x20; │

&#x20; ▼

Knowledge Base Search

&#x20; │

&#x20; ▼

Relevant IT Support Context

&#x20; │

&#x20; ▼

Hugging Face AI Model

&#x20; │

&#x20; ▼

Professional IT Support Response

```



\## Technology Stack



\* Python

\* FastAPI

\* Uvicorn

\* Hugging Face Hub

\* Python-dotenv

\* Pydantic

\* HTML

\* CSS

\* JavaScript



\## Project Structure



```text

ai-it-support-assistant/

│

├── app/

│   ├── \_\_init\_\_.py

│   ├── main.py

│   ├── rag.py

│   ├── ai.py

│   └── documents/

│       └── it\_support\_knowledge.txt

│

├── static/

│   ├── script.js

│   └── style.css

│

├── templates/

│   └── index.html

│

├── .gitignore

├── requirements.txt

└── README.md

```



\## How It Works



1\. The user describes an IT problem through the web interface.

2\. FastAPI receives the question through the `/ask` endpoint.

3\. The RAG component searches the local IT knowledge base.

4\. Relevant knowledge sections are selected.

5\. The retrieved information is provided to the AI model as context.

6\. The AI generates a concise and professional troubleshooting response.

7\. The response is returned to the web interface.



\## API



\### POST `/ask`



Example request:



```json

{

&#x20; "question": "My Windows account is locked. What should I do?"

}

```



Example response:



```json

{

&#x20; "question": "My Windows account is locked. What should I do?",

&#x20; "answer": "A Windows account may become locked after multiple failed login attempts...",

&#x20; "score": 0.16,

&#x20; "sources": \[

&#x20;   "it\_support\_knowledge.txt"

&#x20; ]

}

```



\## Local Setup



Clone the repository and enter the project directory:



```bash

git clone https://github.com/makaz521/ai-it-support-Assistant.git

cd ai-it-support-Assistant

```



Create and activate a virtual environment:



\### Windows



```powershell

python -m venv venv

.\\venv\\Scripts\\Activate.ps1

```



Install dependencies:



```powershell

pip install -r requirements.txt

```



Create a `.env` file:



```text

HF\_TOKEN=your\_huggingface\_token

```



Start the application:



```powershell

python -m uvicorn app.main:app --reload

```



Open:



```text

http://127.0.0.1:8000

```



API documentation is available at:



```text

http://127.0.0.1:8000/docs

```



\## Security



The Hugging Face API token is stored in an environment variable and is excluded from Git using `.gitignore`.



Never commit API keys, access tokens, passwords, or other secrets to the repository.



Security-sensitive actions such as account unlocking, password resets, permission changes, firewall changes, and administrator operations should require appropriate authorization.



\## Current Status



The application is functional locally with:



\* FastAPI backend

\* RAG knowledge retrieval

\* Hugging Face AI response generation

\* Interactive frontend

\* Protected environment variables

\* GitHub repository



\## Future Improvements



\* Authentication and role-based access

\* Persistent conversation history

\* Ticket creation and escalation

\* Integration with IT service-management platforms

\* Improved vector-based retrieval

\* Monitoring and logging

\* Production deployment



