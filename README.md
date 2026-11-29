# Summative Lab: Local RAG-Powered Knowledge Assistant

## Overview

The RAG Knowledge Assistant is a local full-stack AI application that allows users to ask questions about an approved internal knowledge base and receive relevant answers with supporting sources.

The application integrates a React frontend, Flask backend, ChromaDB vector database, and Ollama model service. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant document chunks and provide context to a local language model before generating an answer.

The application runs entirely in a local development environment and does not require an external AI API key or deployment.

## Scenario

Employees need quick access to reliable information from internal documents, including onboarding instructions, product support guidance, security expectations, and workplace FAQs.

Instead of manually searching through multiple documents, employees can submit questions through a simple web interface and receive answers supported by relevant knowledge base sources.

## Learning Goal

Complete a local full-stack AI application by connecting a React frontend, Flask backend, vector database, knowledge base, and model service into a working RAG workflow that returns useful answers with supporting sources.

The project demonstrates the following skills:

- Developing Flask API routes.
- Connecting a backend to a local model service.
- Generating and storing vector embeddings.
- Retrieving relevant document chunks from a vector database.
- Constructing prompts using retrieved context.
- Generating source-backed answers.
- Managing application configuration through environment variables.
- Connecting frontend and backend services.
- Manually testing and documenting an AI application.
- Managing project development using Git and GitHub.

## Tools and Technologies

| Technology | Purpose |
|---|---|
| Python 3.10+ | Backend programming language |
| Flask | Backend API framework |
| React | Frontend user interface |
| Vite | Frontend development server |
| Node.js and npm | Frontend dependency management |
| Pipenv | Python dependency and virtual environment management |
| ChromaDB | Persistent vector database |
| Ollama | Local AI model service |
| Llama 3.2:3b | Answer generation model |
| Nomic Embed Text | Vector embedding model |
| Git and GitHub | Version control |
| dotenv | Environment variable configuration |

## Project Structure

```text
summative-rag-knowledge-assistant-starter/
├── client/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx
│       ├── main.jsx
│       └── styles.css
├── server/
│   ├── app.py
│   ├── config.py
│   ├── documents.py
│   ├── rag_service.py
│   ├── seed_knowledge_base.py
│   ├── vector_store.py
│   ├── requirements.txt
│   ├── Pipfile
│   ├── .env.example
│   └── knowledge_base/
│       ├── onboarding.txt
│       ├── product_support.txt
│       ├── security_guidelines.txt
│       └── workplace_faq.txt
├── .gitignore
└── README.md
```

---

## Task 1: Define the Problem

### Response: Problem Definition

The RAG Knowledge Assistant is designed to help employees quickly find reliable information from an approved internal knowledge base without manually searching multiple documents. Employees can ask questions related to onboarding, product support, security guidelines, and workplace policies through a simple web interface. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate answers based on the available documents. Each response includes supporting sources so users can verify the information and understand where the answer originated. This approach helps reduce unsupported AI-generated responses and improves the reliability of the assistant.

---

## Task 2: Determine the Design

### Response: Design Notes

The application uses a local full-stack architecture that connects a React frontend, Flask backend, ChromaDB vector database, and Ollama model service.

### Application Components

| Component | Responsibility |
|---|---|
| `client/src/App.jsx` | Accepts user questions and displays answers and supporting sources. |
| `server/app.py` | Provides API endpoints and processes incoming requests. |
| `server/config.py` | Manages application configuration through environment variables. |
| `server/documents.py` | Loads knowledge base documents and divides them into chunks. |
| `server/seed_knowledge_base.py` | Prepares and stores knowledge base chunks in the vector database. |
| `server/vector_store.py` | Manages embeddings, document storage, and similarity-based retrieval. |
| `server/rag_service.py` | Retrieves context, constructs prompts, generates answers, and prepares supporting sources. |
| `server/knowledge_base/` | Contains the approved knowledge base documents. |
| ChromaDB | Stores document embeddings and associated source metadata. |
| Ollama | Provides local embedding and answer generation models. |

### Application Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[Flask API]
    C --> D[RAG Service]
    D --> E[Vector Store]
    E --> F[ChromaDB]
    F --> E
    E --> D
    D --> G[Ollama Generation Model]
    G --> D
    D --> C
    C --> H[Answer and Supporting Sources]
    H --> B

    I[Knowledge Base Documents] --> J[Document Loading and Chunking]
    J --> K[Ollama Embedding Model]
    K --> F
```

### Data Flow

1. The user enters a question through the React frontend.
2. The frontend sends a POST request to the Flask `/api/ask` endpoint.
3. The backend passes the question to the RAG service.
4. The question is converted into a vector embedding.
5. ChromaDB retrieves relevant knowledge base chunks using similarity search.
6. The RAG service combines the retrieved context with the user's question.
7. The constructed prompt is sent to the local Ollama generation model.
8. The model generates an answer based on the provided context.
9. The backend returns the answer and supporting sources in JSON format.
10. The frontend displays the response to the user.

---

## Task 3: Develop, Test, and Refine the Code

### Implementation

The core backend functionality was completed in the following files:

- `server/app.py`
- `server/vector_store.py`
- `server/rag_service.py`

The implementation connects the frontend, backend, vector database, knowledge base, and local model service into a functional RAG workflow.

The application uses environment variables to configure the model service, embedding model, generation model, vector database, retrieval settings, and frontend connection.

### Knowledge Base Preparation

The knowledge base was successfully loaded and seeded into ChromaDB.

| Metric | Result |
|---|---|
| Documents loaded | 4 |
| Document chunks prepared | 9 |
| Document chunks stored | 9 |
| Vector collection | `knowledge_assistant` |
| Embedding model | `nomic-embed-text` |
| Generation model | `llama3.2:3b` |
| Retrieved chunks requested per question | 3 |

### Response: Sample Questions and Observations

The application was tested manually in a local development environment. The Flask backend and React frontend started successfully, and the backend health endpoint returned a successful HTTP 200 response.

Three sample questions were submitted through the frontend to evaluate the functionality of the complete RAG workflow. All three questions returned relevant answers.

| Sample Question | Was the Answer Relevant? | Were Useful Sources Returned? | Notes |
|---|---|---|---|
| What should I do if I cannot log into the product dashboard? | Yes | Verify | Expected relevant product support guidance. |
| Why are source-backed answers important? | Yes | Verify | Expected an explanation of answer reliability and verification. |
| What should employees do if they receive a suspicious email? | Yes | Verify | Expected relevant security guidance. |


### Manual Testing Results

| Test | Result |
|---|---|
| Knowledge base document loading | Passed |
| Document chunking | Passed |
| Vector database seeding | Passed |
| Flask backend startup | Passed |
| Backend health endpoint | Passed |
| React frontend startup | Passed |
| Frontend and backend connectivity | Passed |
| Question submission | Passed |
| Answer generation | Passed |
| Answer relevance for three sample questions | Passed |
| Supporting source relevance | Verify |

### Screenshots of Testing Results

API returning successful answer to knowledge based questions:

![alt text](image.png) | ![alt text](image-1.png)

API returning error message when it doesn't have enough information:

![alt text](image-2.png)

Backend successfully running:

![alt text](image-3.png)

## Task 4: Document and Maintain

The project uses Git and GitHub for version control.

Development was organized into feature branches to separate the implementation of the main application components.

The development workflow included:

- Implementing the vector store functionality.
- Implementing the RAG service.
- Completing the Flask API routes.
- Configuring environment variables.
- Performing manual application testing.
- Updating the project documentation.

The repository includes the application source code, approved knowledge base documents, dependency files, environment variable examples, and project documentation.

The actual `.env` file and generated local database files should remain excluded from version control.

---

## Installation and Setup Instructions

### Prerequisites

Clone repository:

```bash
git clone git@github.com:a-gbatie/summative-rag-knowledge-assistant-starter.git
cd summative-rag-knowledge-assistant-starter
```

Before running the application, ensure the following tools are installed:

- Python 3.10 or later
- Pipenv
- Node.js
- npm
- Ollama
- Git

The application runs locally and does not require a paid AI API or an external API key.

### 1. Prepare Ollama

Ensure Ollama is installed and running locally.

Download the required generation and embedding models:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Verify that both models are installed:

```bash
ollama list
```

Optionally, test the generation model:

```bash
ollama run llama3.2:3b "Reply with one short sentence."
```

The Ollama model service should be available at:

```text
http://localhost:11434
```

### 2. Set Up the Flask Backend

From the project root, navigate to the server directory:

```bash
cd server
```

Install the Python dependencies using Pipenv:

```bash
pipenv install --python 3.10
```

Create the local environment configuration file:

```bash
cp .env.example .env
```

Review the `.env` file and ensure that the configured models match the models installed in Ollama.

Activate the virtual environment:

```bash
pipenv shell
```

### Alternative Backend Setup

A standard Python virtual environment can also be used instead of Pipenv.

From the server directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, activate the virtual environment using:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Seed the Knowledge Base

From the server directory, run:

```bash
python seed_knowledge_base.py
```

The seeding script performs the following operations:

1. Loads the approved knowledge base documents.
2. Divides the documents into smaller text chunks.
3. Generates vector embeddings using Ollama.
4. Stores the chunks, embeddings, and source metadata in ChromaDB.

The successful seeding process should produce output similar to:

```text
Loaded 4 documents.
Prepared 9 chunks.
Stored 9 chunks in collection 'knowledge_assistant'.
```

The knowledge base should be seeded before submitting questions through the application.

### 4. Start the Flask Backend

From the server directory, run:

```bash
python app.py
```

Alternatively, the Flask development server can be started using:

```bash
flask --app app run --debug --port 5555
```

The backend runs at:

```text
http://localhost:5555
```

Verify that the backend is running by visiting:

```text
http://localhost:5555/api/health
```

Expected response:

```json
{
  "message": "Backend is running.",
  "status": "ok"
}
```

Keep the backend terminal running.

### 5. Set Up and Start the React Frontend

Open a second terminal from the project root.

Navigate to the client directory:

```bash
cd client
```

Install the frontend dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

Open the frontend URL displayed in the terminal:

```text
http://localhost:5173
```

The frontend should display the RAG Knowledge Assistant interface and indicate that the backend is running.

Keep both the frontend and backend terminals running while using the application.

---

## Using the Application

1. Ensure Ollama is running locally.
2. Ensure the knowledge base has been seeded.
3. Start the Flask backend.
4. Start the React frontend.
5. Open `http://localhost:5173` in a browser.
6. Enter a question related to the knowledge base or select a sample question.
7. Click the **Ask Assistant** button.
8. Review the generated answer.
9. Review the supporting sources returned by the application.

---

## API Routes

### GET `/api/health`

Confirms that the Flask backend is running and available.

#### Example Request

```bash
curl http://localhost:5555/api/health
```

#### Expected Response

```json
{
  "status": "ok",
  "message": "Backend is running."
}
```

### POST `/api/ask`

Receives a user question, retrieves relevant knowledge base context, generates an answer using the local model service, and returns the answer with supporting sources.

#### Request Headers

```text
Content-Type: application/json
```

#### Example Request Body

```json
{
  "question": "What should I do if I cannot log into the product dashboard?"
}
```

#### Example Request Using curl

```bash
curl -X POST http://localhost:5555/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What should I do if I cannot log into the product dashboard?"}'
```

#### Expected Response Format

```json
{
  "answer": "A helpful answer grounded in the knowledge base.",
  "sources": [
    {
      "title": "Product Support Guide",
      "source": "product_support.txt",
      "chunk_index": 0,
      "excerpt": "Relevant source excerpt..."
    }
  ]
}
```

The response above illustrates the expected API structure rather than an actual generated answer.

### Response Fields

| Field | Description |
|---|---|
| `answer` | The answer generated by the local language model. |
| `sources` | Supporting knowledge base sources. |
| `title` | Title of the source document. |
| `source` | Filename of the source document. |
| `chunk_index` | Index of the retrieved document chunk. |
| `excerpt` | Relevant text from the retrieved source. |

---

## Environment Variables

The application uses environment variables to manage configuration without hardcoding settings throughout the application.

Create the local `.env` file from the provided `server/.env.example` file.

```bash
cd server
cp .env.example .env
```

### Configuration Variables

| Variable | Purpose | Local Value |
|---|---|---|
| `OLLAMA_BASE_URL` | URL of the local Ollama model service. | `http://localhost:11434` |
| `GENERATION_MODEL` | Model used to generate answers. | `llama3.2:3b` |
| `EMBEDDING_MODEL` | Model used to generate vector embeddings. | `nomic-embed-text` |
| `CHROMA_PATH` | Local directory used for persistent vector storage. | `./chroma_db` |
| `COLLECTION_NAME` | Name of the ChromaDB collection. | `knowledge_assistant` |
| `KNOWLEDGE_BASE_PATH` | Directory containing the approved knowledge base documents. | `./knowledge_base` |
| `TOP_K` | Number of relevant document chunks requested during retrieval. | `3` |
| `TEMPERATURE` | Controls variation in generated responses. | `0.2` |
| `FLASK_DEBUG` | Enables Flask development debugging. | `True` |
| `CLIENT_ORIGIN` | Frontend origin allowed by the backend. | `http://localhost:5173` |

### Example Environment Configuration

```dotenv
# Local model service
OLLAMA_BASE_URL=http://localhost:11434
GENERATION_MODEL=llama3.2:3b
EMBEDDING_MODEL=nomic-embed-text

# Retrieval settings
CHROMA_PATH=./chroma_db
COLLECTION_NAME=knowledge_assistant
KNOWLEDGE_BASE_PATH=./knowledge_base
TOP_K=3

# Generation settings
TEMPERATURE=0.2

# Local app settings
FLASK_DEBUG=True
CLIENT_ORIGIN=http://localhost:5173
```

The `TOP_K` value requests three relevant chunks during retrieval.

The temperature is set to `0.2` to encourage more consistent and focused generated responses.

The `.env.example` file is included in the repository as a configuration template. The actual `.env` file should not be committed to version control.

---

## Knowledge Base Files

The application uses four approved knowledge base documents located in the `server/knowledge_base/` directory.

| Document | Description |
|---|---|
| `onboarding.txt` | Employee onboarding information and expectations. |
| `product_support.txt` | Product support and troubleshooting guidance. |
| `security_guidelines.txt` | Workplace security guidelines and expectations. |
| `workplace_faq.txt` | Frequently asked workplace questions. |

These documents provide the source information used by the RAG workflow.

During the seeding process, the documents are loaded, divided into smaller chunks, converted into vector embeddings, and stored in ChromaDB with their associated source metadata.

Preserving source information allows the application to return supporting evidence alongside generated answers.

---

## RAG Workflow Description

Retrieval-Augmented Generation (RAG) combines information retrieval with language model generation to produce answers grounded in relevant source documents.

The application separates the RAG workflow into two main stages: knowledge base preparation and question processing.

### Stage 1: Knowledge Base Preparation

1. Load the approved knowledge base documents from `server/knowledge_base/`.
2. Divide the documents into smaller text chunks.
3. Preserve metadata associated with each chunk.
4. Generate vector embeddings using the Ollama `nomic-embed-text` model.
5. Store the embeddings, document chunks, and metadata in a persistent ChromaDB collection.

```mermaid
flowchart LR
    A[Knowledge Base] --> B[Document Loading]
    B --> C[Text Chunking]
    C --> D[Embedding Model]
    D --> E[ChromaDB]
```

### Stage 2: Question Processing

1. The user enters a question through the React frontend.
2. The frontend sends the question to the Flask `/api/ask` endpoint.
3. The backend passes the question to the RAG service.
4. The question is converted into a vector embedding using the embedding model.
5. ChromaDB performs a similarity search to retrieve relevant document chunks.
6. The number of requested chunks is controlled by the `TOP_K` environment variable.
7. The retrieved context is combined with the user's question to construct a prompt.
8. The prompt is sent to the local Ollama `llama3.2:3b` generation model.
9. The model generates an answer using the supplied context.
10. The backend returns the generated answer and supporting source information in JSON format.
11. The React frontend displays the answer and supporting sources.

```mermaid
flowchart TD
    A[User Question] --> B[React Frontend]
    B --> C[Flask API]
    C --> D[RAG Service]
    D --> E[Question Embedding]
    E --> F[ChromaDB Similarity Search]
    F --> G[Retrieved Document Chunks]
    G --> H[Prompt Construction]
    H --> I[Ollama Generation Model]
    I --> J[Generated Answer]
    G --> K[Supporting Sources]
    J --> L[JSON Response]
    K --> L
    L --> M[Frontend Display]
```

### Why Source-Backed Answers Are Important

Source-backed answers allow users to verify generated information against the approved knowledge base.

Retrieving relevant context before generating an answer helps reduce the risk of unsupported or inaccurate responses.

Providing supporting sources also improves transparency by allowing users to understand which documents contributed to the generated answer.

However, source-backed generation does not guarantee that every answer will be accurate. Users should review the supporting sources when making important decisions.

---

## Sample Questions

The following sample questions can be used to evaluate the application:

1. What should I do if I cannot log into the product dashboard?
2. Why are source-backed answers important?
3. What should employees do if they receive a suspicious email?
4. What should a support agent do if the knowledge base does not answer a customer question?
5. What should a new employee complete during the first week?

### Testing Observations

Three sample questions were tested through the frontend, and all three returned relevant answers.

| Sample Question | Was the Answer Relevant? | Were Useful Sources Returned? | Notes |
|---|---|---|---|
| What should I do if I cannot log into the product dashboard? | Yes | Verify | Expected product support guidance. |
| Why are source-backed answers important? | Yes | Verify | Expected an explanation of reliability and source verification. |
| What should employees do if they receive a suspicious email? | Yes | Verify | Expected security guidance related to suspicious emails. |

---

## Troubleshooting

### Ollama Connection Issues

If the application cannot connect to the local model service, confirm that Ollama is running.

Verify the installed models:

```bash
ollama list
```

If a required model is missing, download it:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Ensure that the model names in the `.env` file match the installed models.

### Backend Connection Issues

Confirm that the Flask backend is running on port `5555`.

Visit:

```text
http://localhost:5555/api/health
```

The `/api/health` endpoint should return a successful response.

Visiting the backend root URL or `/health` instead of `/api/health` may return a 404 response because those routes are not defined.

### Frontend Connection Issues

Confirm that the React frontend is running:

```bash
cd client
npm run dev
```

Ensure that the frontend origin matches the `CLIENT_ORIGIN` environment variable.

### Missing Knowledge Base Content

If the application cannot retrieve knowledge base content, confirm that the documents exist in the configured knowledge base directory.

From the server directory, run:

```bash
python seed_knowledge_base.py
```

Confirm that the document chunks were successfully stored in the vector database.

### ChromaDB Telemetry Warnings

Telemetry warnings were observed during the knowledge base seeding process.

These warnings did not prevent the documents from being loaded, chunked, embedded, or stored successfully during manual testing.

If seeding fails, review the complete terminal output to determine whether the issue is related to telemetry, dependency compatibility, or another application error.

---

## Git and Version Control

The project uses Git and GitHub to track development changes.

Feature branches were used to separate the implementation of individual application components.

| Branch | Purpose |
|---|---|
| `main` | Main project branch. |
| `feature/vector-store` | Vector database and retrieval implementation. |
| `feature/rag-service` | RAG workflow and model service implementation. |
| `feature/app` | Flask API route implementation. |
| `feature/env` | Environment configuration and application testing. |
| `feature/README` | Project documentation. |

Local configuration files, virtual environments, installed dependencies, and generated vector database files should be excluded from version control where appropriate.

---
