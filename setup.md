# Environment & Project Setup Guide

Before running the Ride AI Agent, you need to properly set up your development environment and obtain the necessary API keys. Follow this guide to get everything ready.

## 1. Prerequisites
Ensure you have the following installed on your machine:
* **Python 3.10** or higher.
* A code editor like **Visual Studio Code (VSCode)**.
* Git (optional, if you are cloning a repository).

---

## 2. Obtain API Keys
This project relies on two external services. You need to create free accounts and get API keys for both:

### A. Groq API (For the LLM AI Engine)
1. Go to [console.groq.com](https://console.groq.com/).
2. Create an account or log in.
3. Navigate to the **API Keys** section in the left sidebar.
4. Click **Create API Key**.
5. Copy the generated key (it usually starts with `gsk_`). Keep it safe.

### B. OpenRouteService API (For Maps & Distances)
1. Go to [openrouteservice.org](https://openrouteservice.org/).
2. Sign up for a free account and log in.
3. Go to your **Dashboard**.
4. Under the "Tokens" section, select "Free" and create a new token.
5. Copy the generated API token.

---

## 3. Configure the `.env` File
The project uses a `.env` file to securely store your API keys so they aren't hardcoded in the scripts.

1. In the root directory of your project (where `run.py` is located), create a new file named `.env`.
2. Open `.env` in your text editor and paste the following structure:

```env
HOST=127.0.0.1
PORT=8000

# Replace the values below with the actual keys you generated
GROK_API_KEY=your_groq_api_key_here
ORS_API_KEY=your_openrouteservice_api_key_here
```
3. Replace `your_groq_api_key_here` and `your_openrouteservice_api_key_here` with the keys you copied in Step 2. Save the file.

---

## 4. Prepare the Python Environment
Open your terminal inside the project directory and run these commands to isolate and install your dependencies:

**Create the virtual environment:**
```powershell
python -m venv venv
```

**Activate it:**
* Windows: `.\venv\Scripts\activate`
* Mac/Linux: `source venv/bin/activate`

**Install the required libraries:**
```powershell
pip install -r requirements.txt
```

---

## Next Steps
Your environment is now fully set up! 
Please refer to the `run.md` file for instructions on how to actually start the server and view the UI.
