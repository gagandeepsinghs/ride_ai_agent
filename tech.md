# Ride AI Agent - Technical Documentation

This document outlines the architecture, data flow, and technology stack powering the Ride AI Agent.

---

## 1. Project Architecture

The project follows a modular, clean-architecture approach. The responsibilities are clearly divided into distinct layers:

- **Frontend (Presentation Layer)**: A vanilla HTML/CSS/JS dashboard that handles user input, renders maps using Leaflet, and communicates with the backend via REST APIs. It also utilizes native browser APIs for Text-to-Speech voiceovers.
- **API Layer (FastAPI)**: Serves the web interface and handles the core `POST /ride/recommend` endpoint.
- **Core Engine**: The orchestrator (`recommendation_engine.py`) that coordinates the workflow between AI understanding, mapping, pricing, and decision-making.
- **Services Layer**: Dedicated connector modules for external APIs (`ai_service.py` for Groq, `maps_service.py` for OpenRouteService, and `fare_service.py` for local pricing algorithms).

---

## 2. Project Flowchart

The following diagram illustrates what happens when a user types a natural language ride request:

```mermaid
sequenceDiagram
    participant User
    participant Frontend (UI)
    participant FastAPI (Backend)
    participant AI Service (Groq)
    participant Map Service (ORS)
    participant Fare & Decision Engines

    User->>Frontend (UI): "Get me a cheap ride from CP to Noida"
    Frontend (UI)->>FastAPI (Backend): POST /ride/recommend
    FastAPI (Backend)->>AI Service (Groq): Send prompt (Hinglish/English)
    Note right of AI Service (Groq): Extracts Intent & Translates Locations
    AI Service (Groq)-->>FastAPI (Backend): JSON (Pickup, Destination, Priority)
    
    FastAPI (Backend)->>Map Service (ORS): Geocode Pickup & Destination
    Map Service (ORS)-->>FastAPI (Backend): Coordinates (Lat/Lng)
    FastAPI (Backend)->>Map Service (ORS): Get Directions & Distance
    Map Service (ORS)-->>FastAPI (Backend): Distance, Duration, Route Geometry
    
    FastAPI (Backend)->>Fare & Decision Engines: Calculate Fares & Pick Best Ride
    Fare & Decision Engines-->>FastAPI (Backend): Final Ride Options (Uber, Ola, etc.)
    
    FastAPI (Backend)-->>Frontend (UI): Full Response Payload
    Frontend (UI)->>Frontend (UI): Plot Leaflet Map & Render Cards
    Frontend (UI)->>User: Text-to-Speech (Voiceover reading results)
```

---

## 3. Technology Stack & Libraries

### **Backend Frameworks**
* **Python**: The core programming language.
* **FastAPI**: Used as the web framework. It was chosen for its high performance, async capabilities, and automatic JSON validation.
* **Uvicorn**: An ASGI web server implementation for Python. Used to run the FastAPI application efficiently.

### **AI & Intelligence**
* **Groq API (`groq` / `openai` client)**: Powering the LLM inference. Specifically using the `llama-3.3-70b-versatile` model. 
  * *Purpose*: Responsible for natural language understanding. It parses user prompts (in English, Hindi, or Hinglish) and transforms unstructured text into structured JSON data.

### **Mapping & Geolocation**
* **OpenRouteService (ORS) API**: 
  * *Purpose*: Used for Geocoding (turning location names into Latitude/Longitude) and Routing (calculating distance, duration, and drawing the actual road paths between two points).

### **Frontend Technologies**
* **Vanilla HTML, CSS, JavaScript**: No heavy frameworks (like React or Vue) were used, keeping the application lightweight, blazing fast, and easy to run locally.
* **Leaflet.js**: 
  * *Purpose*: An open-source interactive mapping library. It takes the GeoJSON coordinate paths from ORS and draws the interactive street map directly on the dashboard.
* **FontAwesome**: Used for all the scalable UI icons (cars, robots, avatars, etc.).
* **Web Speech API**: 
  * *Purpose*: A native browser API utilized for the Text-to-Speech (TTS) engine, allowing the AI to read the recommended rides out loud using customizable voices (Male/Female).

### **Data Parsing & Management**
* **Pydantic**: Used for strict data validation (built into FastAPI).
* **Python `requests`**: For making synchronous HTTP requests to external APIs (like ORS).
* **Python `python-dotenv`**: For securely managing sensitive API keys and environment variables out of the source code.
