# 🚗 Ride AI Agent

Welcome to the **Ride AI Agent** project! 

The Ride AI Agent is an intelligent, highly interactive web application designed to act as your personal ride-booking assistant. By combining advanced Large Language Models (LLMs) with real-time routing APIs, this agent can understand natural language requests (even in broken English, Hindi, or Hinglish) and automatically find the best, most cost-effective rides for you.

---

## ✨ Key Features

* **Multilingual Natural Language Understanding:** You don't need to fill out rigid forms. Just type something like *"mujhe sector 67 se airport jana hai saste me"* or *"drop me to CP fast"*. The AI understands your intent, prioritizes your needs (cheap, fast, comfort), and translates your locations automatically.
* **Realistic Dynamic Pricing Engine:** The backend accurately calculates fares based on distance and expected traffic duration, applying real-world ride-hailing algorithms (including long-distance intercity discounts) for providers like Uber Go, Ola Mini, and Rapido Bike.
* **Interactive Live Mapping:** Integrated with Leaflet.js and OpenRouteService, the dashboard instantly plots your pickup and destination points on a live map, tracing the exact turn-by-turn road paths (just like Google Maps).
* **Smart Voiceover (TTS):** The agent comes alive with a built-in Text-to-Speech engine. It will read your ride recommendations out loud, with options to choose between Male and Female voices or mute entirely.
* **Premium Dashboard UI:** A beautiful, responsive glassmorphism dashboard that dynamically adapts to desktop, tablet, and mobile screens. It also includes local browser storage to save your ride history.

---

## 🧠 How It Works

1. **Input:** You type a conversational ride request in the chat interface.
2. **AI Processing:** The backend sends your prompt to **Groq (Llama 3)**, which extracts the pickup, destination, and your priority (e.g., speed vs. cost).
3. **Geocoding & Routing:** The extracted locations are sent to **OpenRouteService (ORS)** to get exact coordinates and the real-world road path geometry.
4. **Decision Engine:** The custom Fare Service calculates the prices, and the Decision Engine picks the absolute best ride for your specific priority.
5. **Output:** The UI updates dynamically to show the map, the pricing cards, and uses voice synthesis to read the recommendation to you.

---

## 📚 Project Documentation

To keep things organized, the documentation for this project has been split into specific guides. Please refer to the following files to get started:

1. **[tech.md](./tech.md)**: Read this to understand the underlying architecture, view the system flowchart, and learn about the tech stack and libraries used.
2. **[setup.md](./setup.md)**: Read this if you are a new developer. It explains how to obtain the necessary API keys (Groq, ORS), configure your `.env` file, and set up your Python environment.
3. **[run.md](./run.md)**: Read this for quick, day-to-day commands on how to activate your environment, start the FastAPI server, and open the dashboard.

---

**Developed with ❤️ for intelligent, seamless transit.**
