# 🔍 **Smart Web Researcher & Content Generator**

*A fully automated research assistant built with Selenium, FastAPI, SQL, and AI Agents.*

---

## 🚀 **Overview**

**Smart Web Researcher** is an automated system that takes any topic, scrapes real articles from the web, stores them into a structured database, and uses AI agents to generate summaries and answer user questions based only on the scraped content.

In short:

> You give it a topic → it fetches real data → stores it → summarizes → answers questions.

This project demonstrates real-world skills recruiters care about:

* Browser automation (Selenium)
* Backend API design (FastAPI)
* Database modeling + SQL
* RAG-style AI agents using embeddings + GPT
* Clean, modular Python architecture

---

## 🧠 **Key Features**

### 🔹 **Automated Web Scraping via Selenium**

* Opens Google Search for the given topic
* Extracts top search results
* Visits article pages
* Collects:

  * Title
  * URL
  * Main content
  * Published timestamp (if available)

### 🔹 **Secure Data Storage (SQLite + SQLAlchemy)**

Tables:

* **topics**
* **articles**
* **interactions (optional)**

All scraped data is persisted and accessible for later analysis.

### 🔹 **FastAPI Backend**

Exposes four clean endpoints:

| Endpoint    | Purpose                                     |
| ----------- | ------------------------------------------- |
| `/scrape`   | Trigger Selenium scraping                   |
| `/articles` | Retrieve all stored articles for a topic    |
| `/summary`  | Generate multi-article summary via AI       |
| `/ask`      | Answer questions using only scraped content |

Swagger UI (`/docs`) makes the API easy to test.

### 🔹 **AI Summary Agent**

Uses OpenAI GPT to:

* Combine multiple articles
* Produce structured bullet summaries
* Highlight arguments + evidence
* Provide follow-up research questions

### 🔹 **AI Question-Answering Agent (Mini RAG)**

* Chunks stored articles
* Generates embeddings using `text-embedding-3-small`
* Ranks chunks via cosine similarity
* Sends only the relevant context to GPT
* Produces grounded answers (no hallucinations)

---

## 🏗️ **Architecture**

```
User → FastAPI → Selenium Scraper → SQLite DB → AI Agents → Output
```

### Layers:

* **app/scraper/** → Selenium logic
* **app/services/** → Orchestration logic
* **app/models.py** → SQLAlchemy models
* **app/agents/** → AI summarizer + QA agent
* **app/main.py** → FastAPI server

---

## 📂 **Project Structure**

```
app/
 ├── agents/
 │    ├── summarizer.py
 │    ├── qa_agent.py
 │    └── __init__.py
 ├── scraper/
 │    └── google_scraper.py
 ├── services/
 │    └── scrape_service.py
 ├── utils/
 │    └── cleaner.py
 ├── database.py
 ├── models.py
 ├── schemas.py
 └── main.py
scripts/
 ├── test_scrape.py
 └── debug_scrape.py
chromedriver.exe
README.md
requirements.txt
```

---

## 🔧 **Technologies Used**

| Category     | Tools                   |
| ------------ | ----------------------- |
| Language     | Python                  |
| Web Scraping | Selenium (ChromeDriver) |
| Backend      | FastAPI                 |
| Database     | SQLite + SQLAlchemy     |
| AI           | OpenAI GPT + Embeddings |
| Testing      | Swagger UI              |
| Other        | Virtualenv, Pydantic    |

---

## ⚙️ **Installation & Setup**

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/smart-web-researcher.git
cd smart-web-researcher
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Set OpenAI API Key

PowerShell:

```powershell
$env:OPENAI_API_KEY="sk-your-key-here"
```

### 4️⃣ Run FastAPI server

```bash
uvicorn app.main:app --reload
```

### 5️⃣ Open documentation

👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📌 **Usage Examples**

### ✔ Trigger scraping

```
GET /scrape?topic=blockchain%20india&max_results=5
```

### ✔ Fetch stored articles

```
GET /articles?topic=blockchain%20india
```

### ✔ Generate an AI summary

```
GET /summary?topic=blockchain%20india
```

### ✔ Ask a question about the scraped content

```
GET /ask?topic=blockchain%20india&question=What%20regulatory%20issues%20were%20mentioned?
```

---

## 🎯 **Why This Project Stands Out**

This project shows:

* Real browser automation
* Real data extraction
* Clean API architecture
* Modular Python coding
* SQL-backed persistence
* Real RAG-style AI reasoning
* Ability to stitch multiple technologies into a working system

It’s exactly the kind of project that proves you’re **industry-ready** as an AI/Backend/SWE intern.

---

## 🔮 **Future Enhancements**

* Chrome DevTools protocol scraping (faster than Selenium)
* Caching + rate limiting
* Postgres instead of SQLite
* Frontend dashboard for summaries
* Vector database for persistent embeddings
* User accounts + saved research sessions

---

## 📝 **License**

MIT License.
