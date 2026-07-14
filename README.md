# KisanMitra – AI Smart Farming Advisor 🌾

> **IBM Granite · watsonx.ai · RAG · Multilingual · Real-time Data**
> 
> Problem Statement #9 – AI Agent for Smart Farming Advice

---

## Overview

**KisanMitra** (Farmer's Friend) is an AI-powered agricultural advisory agent built for small-scale Indian farmers. It combines **IBM Granite 13B Instruct** (via IBM watsonx.ai) with **Retrieval-Augmented Generation (RAG)** to deliver real-time, localised, and grounded farming advice.

Farmers can ask questions in **English, Hindi, or 7 other regional languages** and get instant guidance on:

| Domain | Examples |
|--------|---------|
| 🌾 Crop Recommendations | "Which Kharif crop suits my soil?" |
| 🌤️ Weather Forecasts | "Will it rain this week in Punjab?" |
| 💰 Mandi Prices | "Aaj tamatar ka bhav kya hai?" |
| 🐛 Pest & Disease Control | "How to treat Fall Armyworm?" |
| 💧 Irrigation Advice | "When should I irrigate wheat?" |
| 🏛️ Government Schemes | "Tell me about PM-KISAN" |
| 🌱 Soil & Fertilizer | "What NPK should I use for cotton?" |

---

## Architecture

```
Farmer Query (any language)
        │
        ▼
 ┌─────────────────────────────────────────────────────────────┐
 │              KisanMitra Agent Orchestrator                   │
 │                                                              │
 │  ┌─────────────┐  ┌──────────────┐  ┌────────────────────┐  │
 │  │  Language   │  │   Intent     │  │  Location          │  │
 │  │  Detection  │  │  Detection   │  │  Extraction        │  │
 │  │ (langdetect)│  │  (7 intents) │  │  (15 Indian states)│  │
 │  └─────────────┘  └──────────────┘  └────────────────────┘  │
 │                                                              │
 │  ┌─────────────────────┐   ┌───────────────────────────┐    │
 │  │   RAG Retrieval     │   │  Live Data Fetchers        │    │
 │  │                     │   │                            │    │
 │  │ IBM Slate-125M      │   │ • Open-Meteo (weather)     │    │
 │  │ Embeddings          │   │ • Agmarknet (mandi prices) │    │
 │  │        +            │   │ • Regional soil profiles   │    │
 │  │ ChromaDB Vector DB  │   │                            │    │
 │  │ (20+ agri docs)     │   │                            │    │
 │  └─────────────────────┘   └───────────────────────────┘    │
 │                                                              │
 │  ┌────────────────────────────────────────────────────────┐  │
 │  │          IBM Granite 13B Instruct (watsonx.ai)         │  │
 │  │          Grounded generation with RAG context          │  │
 │  └────────────────────────────────────────────────────────┘  │
 └─────────────────────────────────────────────────────────────┘
        │
        ▼
 Response translated back to farmer's language
```

---

## Technology Stack

| Component | Technology |
|-----------|-----------|
| **LLM** | IBM Granite 13B Instruct v2 (watsonx.ai) |
| **Embeddings** | IBM Slate-125M English RTRVR (watsonx.ai) |
| **Vector Database** | ChromaDB (persistent local store) |
| **RAG Framework** | LangChain + custom pipeline |
| **Backend API** | FastAPI (Python) |
| **Weather Data** | Open-Meteo API (free, no key needed) |
| **Market Prices** | Agmarknet via data.gov.in API |
| **Translation** | deep-translator (Google Translate) |
| **Language Detection** | langdetect |
| **Frontend** | Vanilla HTML/CSS/JS (no dependencies) |

---

## IBM Cloud Services Used

1. **IBM watsonx.ai** – Hosts IBM Granite 13B Instruct model for text generation
2. **IBM Slate-125M English RTRVR** – IBM's embedding model for RAG retrieval
3. **IBM Watson Assistant** *(optional)* – For enhanced dialog management

> All IBM services are accessed via the `ibm-watsonx-ai` Python SDK using the IBM Cloud Lite tier.

---

## Quick Start

### Prerequisites
- Python 3.10+
- IBM Cloud account (free Lite tier) → [cloud.ibm.com](https://cloud.ibm.com)
- watsonx.ai project → [dataplatform.cloud.ibm.com](https://dataplatform.cloud.ibm.com)

### 1. Clone & Install

```bash
git clone <repo-url>
cd smart-farm
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your IBM Cloud credentials
```

Required `.env` values:
```
WATSONX_API_KEY=<your IBM Cloud API key>
WATSONX_PROJECT_ID=<your watsonx.ai project ID>
```

### 3. Run

```bash
python run.py
```

Open **http://localhost:8000** in your browser.

### 4. Run Tests

```bash
pytest tests/ -v
```

---

## Project Structure

```
smart-farm/
├── app/
│   ├── main.py                  # FastAPI app
│   ├── config.py                # Settings / env vars
│   ├── agent/
│   │   └── orchestrator.py      # Main agent logic (intent, RAG, Granite)
│   ├── llm/
│   │   └── granite_client.py    # IBM Granite client + stub fallback
│   ├── rag/
│   │   ├── vector_store.py      # ChromaDB ingestion & retrieval
│   │   └── knowledge_loader.py  # Seed KB loader
│   └── utils/
│       ├── data_fetcher.py      # Weather, mandi, soil APIs
│       └── language.py          # Detection & translation
├── data/
│   ├── knowledge_base/
│   │   └── agri_knowledge.py    # 20+ seed agricultural documents
│   └── chroma_db/               # (auto-created) vector database
├── frontend/
│   └── index.html               # Farmer-friendly web UI
├── tests/
│   └── test_agent.py            # Pytest test suite (100+ assertions)
├── run.py                       # Uvicorn launcher
├── requirements.txt
└── .env.example
```

---

## API Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `GET /` | GET | Serves frontend UI |
| `GET /health` | GET | Health check + IBM status |
| `POST /api/chat` | POST | Main farmer chat endpoint |
| `POST /api/weather` | POST | Weather forecast (lat/lon) |
| `POST /api/mandi-prices` | POST | Mandi prices (commodity/state) |
| `GET /api/soil-info/{state}` | GET | Soil profile for Indian state |

### Chat Request
```json
{
  "message": "Which crop should I plant in Punjab this season?",
  "session_id": "farmer-123",
  "latitude": 30.9010,
  "longitude": 75.8573
}
```

### Chat Response
```json
{
  "response": "For Punjab this Kharif season, Paddy (Rice) and Maize are ideal...",
  "language": "en",
  "intents": ["crop", "weather"],
  "sources": ["Agricultural Knowledge Base (RAG)", "Open-Meteo Weather API"],
  "session_id": "farmer-123"
}
```

---

## Features

- ✅ **Multilingual**: Supports 9 Indian languages (auto-detect)
- ✅ **RAG-grounded**: All responses backed by agricultural knowledge base
- ✅ **Real-time weather**: 7-day forecasts with farming tips
- ✅ **Live mandi prices**: Commodity prices across Indian markets  
- ✅ **Session memory**: Maintains conversation context across turns
- ✅ **Demo mode**: Works without IBM credentials for development
- ✅ **Mobile-friendly**: Responsive UI for smartphone access
- ✅ **Government schemes**: PM-KISAN, Fasal Bima, KCC, Soil Health Card

---

## Demo Mode

When IBM watsonx.ai credentials are not configured, KisanMitra automatically falls back to **Demo Mode** with pre-built intelligent responses for each farming topic. This allows full UI testing without credentials.

---

## License

MIT License – See LICENSE file.

---

*Built for IBM Smart Farming Hackathon · Problem Statement #9*
