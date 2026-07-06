# How to Run: Ride AI Agent

Follow these step-by-step instructions to successfully run the Ride AI Agent on your local machine.

## Prerequisites
Make sure you have **Python 3.10+** installed on your system.

---

## 1. Setup Virtual Environment
It is highly recommended to use a virtual environment to manage project dependencies.

Open your terminal (PowerShell or Command Prompt) and navigate to the project directory:
```powershell
cd E:\All_Projects\ride_ai_agent
```

Create a new virtual environment (if you haven't already):
```powershell
python -m venv venv
```

Activate the virtual environment:
* **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\activate
  ```
* **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

---

## 2. Install Dependencies
With your virtual environment activated, install all required Python packages from the `requirements.txt` file:

```powershell
pip install -r requirements.txt
```

---

## 3. Environment Configuration
Ensure you have an `.env` file in the root directory (same folder as `run.py`) containing your API keys. It should look like this:

```env
HOST=127.0.0.1
PORT=8000

GROK_API_KEY=your_groq_api_key_here
ORS_API_KEY=your_openrouteservice_api_key_here
```
*(Note: Despite the variable name being `GROK_API_KEY`, ensure you are using a valid Groq API key starting with `gsk_`)*

---

## 4. Start the Application
To launch the backend server and frontend interface, simply run:

```powershell
python run.py
```

If successful, you will see a large launch graphic in your terminal indicating the server is running.

---

## 5. Access the Dashboard UI
Once the server is running, hold `Ctrl` (or `Cmd` on Mac) and click the link displayed in your terminal, or manually open your web browser and navigate to:

👉 **http://127.0.0.1:8000/ui**

You can now use the fully functional Ride AI Agent!
