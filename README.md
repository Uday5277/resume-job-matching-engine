🚀 **AI-Powered Resume-Job Matcher**
A high-performance, distributed microservices platform that uses Natural Language Processing (NLP) to calculate the semantic similarity between resumes and job descriptions. Built with a focus on scalability, asynchronous communication, and intelligent caching.

🔗** Live Demo**
Backend API Gateway: https://resume-matcher-backend-lh46.onrender.com

ML Inference Service: https://resume-matcher-ml.onrender.com

API Documentation: https://resume-matcher-ml.onrender.com/docs

🏗️ **System Architecture**
The platform is designed using a Microservices Architecture to ensure independent scaling of the compute-heavy ML engine and the I/O-heavy API gateway.

**API Gateway (Node.js/Express):** Orchestrates requests, handles PDF uploads via Multer, and manages the caching logic.

**ML Inference Engine (FastAPI/Python):** Performs text extraction (PyMuPDF), NLP preprocessing (NLTK), and similarity math (TF-IDF + Cosine Similarity).

**Caching Layer (Redis Cloud):** Stores deterministic results based on SHA-256 hashes of input data to eliminate redundant computations.

**Containerization (Docker):** Entire stack is containerized for environment parity and simplified deployment via Docker Compose.

🛠️** Tech Stack**
**Languages:** Python (3.11), Node.js (ESM)

**ML/NLP: **Scikit-learn, NLTK, PyMuPDF

**Frameworks:** FastAPI, Express.js

**Database/Cache:** Redis Cloud

**DevOps:** Docker, Docker Compose, GitHub Actions, Render

⚡ **Performance Optimization**
One of the core features of this project is its Performance Engineering layer:

**Inference Caching:** By hashing the resume + job_description pair, the system skips the ML pipeline for repeat requests, serving results from Redis in <50ms compared to ~1.5s for a full compute cycle.

**Stateless Inference:** The ML service is completely stateless, allowing it to scale horizontally to handle high traffic.

🚀 **Getting Started (Local)**
Clone the repo:

Bash
git clone https://github.com/your-username/resume-job-matching-engine.git
Configure .env: Add your REDIS_URL and ML_SERVICE_URL.

Run with Docker:

Bash
docker-compose up --build
📊 API Example
POST /api/match

Bash
curl -X POST "https://resume-matcher-backend-lh46.onrender.com/api/match" \
     -F "resume=@my_resume.pdf" \
     -F "job_description=Looking for a Node.js and Python developer..."
