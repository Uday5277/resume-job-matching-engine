# 🚀 AI-Powered Resume–Job Matcher

A production-ready, distributed microservices platform that uses **Natural Language Processing (NLP)** to compute semantic similarity between resumes and job descriptions.  
The system is engineered with a strong focus on **scalability, fault tolerance, and performance optimization**, rather than heavy model complexity.

---

## 🔗 Live Services

- **Backend API Gateway**  
  https://resume-matcher-backend-lh46.onrender.com

- **ML Inference Service**  
  https://resume-matcher-ml.onrender.com

- **ML API Documentation (Swagger)**  
  https://resume-matcher-ml.onrender.com/docs

---

## 🏗️ System Architecture

The platform follows a **microservices architecture**, separating I/O-heavy request handling from compute-intensive ML inference to enable independent scaling and maintainability.

### Components

- **API Gateway (Node.js / Express)**  
  Acts as the orchestration layer:
  - Handles resume PDF uploads using Multer  
  - Validates requests and manages service-to-service communication  
  - Implements Redis-based caching to avoid redundant ML computation  

- **ML Inference Engine (FastAPI / Python)**  
  A stateless service responsible for:
  - Resume text extraction using PyMuPDF  
  - NLP preprocessing (tokenization, lemmatization, stopword removal)  
  - Similarity computation using TF-IDF vectorization and cosine similarity  

- **Caching Layer (Redis Cloud)**  
  - Stores deterministic inference results using **SHA-256 hashes** of `(resume_text + job_description)`  
  - Eliminates repeated computation for identical inputs  

- **Containerization (Docker)**  
  - All services are containerized for environment parity  
  - Local and production deployments are standardized via Docker Compose  

---

## 🛠️ Tech Stack

### Languages
- Python 3.11
- Node.js (ESM)

### ML / NLP
- Scikit-learn  
- NLTK  
- PyMuPDF  

### Frameworks
- FastAPI  
- Express.js  

### Cache
- Redis Cloud  

### DevOps & Infrastructure
- Docker  
- Docker Compose  
- GitHub Actions (CI/CD)  
- Render (Deployment)

---

## ⚡ Performance Engineering Highlights

Performance and scalability were treated as **first-class concerns** in the system design.

### 🔹 Inference Caching
- Each request is hashed using SHA-256  
- Identical resume–job pairs are served directly from Redis  
- **Latency improvement:**  
  - Cached response: **< 50 ms**  
  - Fresh ML inference: **~1.5 seconds**

### 🔹 Stateless ML Service
- The ML inference engine maintains no internal state  
- Enables horizontal scaling under high request volume  
- Simplifies deployment and fault recovery

### 🔹 Fault Tolerance
- Redis failures degrade performance gracefully (cache bypass)  
- Core inference pipeline remains functional without cache dependency  

---

## 🚀 Local Setup

### Prerequisites
- Docker
- Docker Compose

### Clone Repository
```bash
git clone https://github.com/your-username/resume-job-matching-engine.git
cd resume-job-matching-engine

Environment Configuration:

Create a .env file and configure:

REDIS_URL=<your_redis_url>
ML_SERVICE_URL=http://ml-service:8000

Run Services
docker-compose up --build


All services (backend, ML service, Redis) will start with a single command.

📊 API Usage Example
Endpoint
POST /api/match

Sample Request
curl -X POST "https://resume-matcher-backend-lh46.onrender.com/api/match" \
  -F "resume=@my_resume.pdf" \
  -F "job_description=Looking for a Node.js and Python developer with Docker experience"

Sample Response
{
  "similarity_score": 0.76,
  "matched_skills": ["node.js", "python", "docker"],
  "missing_skills": ["redis"]
}
