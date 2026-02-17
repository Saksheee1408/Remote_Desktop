# COMPLETE PROJECT GUIDE: Remote Desktop Connection Center

This document is designed for a complete beginner. It explains exactly what this project is, how it works, what technologies are used, and step-by-step instructions on how to run it from scratch.

---

## 1. 🌟 What is this Project?

This is a **Remote Desktop Connection Manager**. 

Imagine you are at home and want to access your work computer (Windows). Typically, you would need to install special software like TeamViewer or use the "Remote Desktop Connection" app on Windows.

**This project allows you to access that Windows computer directly inside your Web Browser (Chrome, Edge, Firefox), without installing anything on your device.**

It provides a simple, modern webpage where you enter the IP address, username, and password of the remote computer, and it instantly opens that computer's screen in your browser tab.

---

## 2. 🏛️ The Architecture: How It Works

This system is built like a relay race with 3 main runners (containers) and 2 coordinators (backend/frontend).

### The "Core Engine" (Docker Containers)
These 3 run in the background and do the heavy lifting:

1.  **`guacd` (The Translator)**:
    *   **Role**: It speaks "RDP" (Remote Desktop Protocol), which is the language Windows computers use.
    *   **Job**: It connects to the remote Windows PC and translates the screen images into a format your web browser understands.

2.  **`postgres` (The Brain)**:
    *   **Role**: A Database.
    *   **Job**: It stores configuration data for the system. It remembers user sessions and connection histories so things don't break when you restart.

3.  **`guacamole` (The Web Server)**:
    *   **Role**: The Official Apache Guacamole Web App.
    *   **Job**: This is the engine that serves the remote desktop interface. It takes the translation from `guacd` and shows it to you.

### The "Custom Interface" (Our Code)
These are the parts *we* wrote to make it easy to use:

4.  **Backend (Python FastAPI)**:
    *   **File**: `backend/main.py`
    *   **Job**: It acts as a middleman. When you click "Connect" on our website, this Python script talks to the `guacamole` server to secretly create a new connection session for you. It handles all the complex API work.

5.  **Frontend (Angular)**:
    *   **Files**: `frontend/src/...`
    *   **Job**: The beautiful webpage you see. It has the form where you type "IP Address", "Username", and "Password".

---

## 3. 🛠️ Prerequisites (What you need installed)

Before running anything, ensure you have these 3 tools installed on your computer:

1.  **Docker Desktop**:
    *   **Why?**: To run the database and Guacamole servers.
    *   **Download**: [https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/) (Install and make sure it is running!)

2.  **Python (version 3.10 or higher)**:
    *   **Why?**: To run the Backend API.
    *   **Download**: [https://www.python.org/downloads/](https://www.python.org/downloads/)
    *   *Note during install*: Check the box "Add Python to PATH".

3.  **Node.js (version 18 or higher)**:
    *   **Why?**: To run the Frontend Website.
    *   **Download**: [https://nodejs.org/en/download/](https://nodejs.org/en/download/) (Choose "LTS" version).

---

## 4. 🚀 Step-by-Step Instructions to Run

You will need to open **3 separate terminal windows** (Command Prompt or PowerShell) and keep them open.

### 🟢 TERMINAL 1: The Infrastructure (Docker)
This starts the database and Guacamole engine.

1.  Open a terminal in the project folder `guacamole-docker-compose`.
2.  Run the initialization script (only needed the first time):
    ```powershell
    # On Windows (Git Bash or similar recommended, or run commands manually)
    # If you have Git Bash:
    ./prepare.sh
    
    # If you are using standard PowerShell and "./prepare.sh" fails, run this instead:
    docker run --rm "guacamole/guacamole:1.6.0" /opt/guacamole/bin/initdb.sh --postgresql > init/initdb.sql
    ```
3.  Start the containers:
    ```powershell
    docker compose up -d
    ```
    *(Wait about 60 seconds for the database to finish starting up).*

4.  Check if they are running:
    ```powershell
    docker ps
    ```
    *You should see 3 items: `guacamole_compose`, `guacd_compose`, and `postgres_guacamole_compose`.*

---

### 🔵 TERMINAL 2: The Backend (Python API)
This starts the logic that creates connections.

1.  Open a **NEW** terminal window.
2.  Navigate to the `backend` folder:
    ```powershell
    cd backend
    ```
3.  Install the required libraries (only needed the first time):
    ```powershell
    pip install -r requirements.txt
    ```
4.  Start the server:
    ```powershell
    # This command runs the server and auto-reloads if you change code
    python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
    ```
    *You should see "Application startup complete".*

---

### 🟠 TERMINAL 3: The Frontend (User Interface)
This starts the website you connect to.

1.  Open a **NEW** terminal window.
2.  Navigate to the `frontend` folder:
    ```powershell
    cd frontend
    ```
3.  Install the dependencies (only needed the first time):
    ```powershell
    npm install
    ```
4.  Start the website:
    ```powershell
    npx ng serve --proxy-config proxy.conf.json --open
    ```
    *Your browser should automatically open to `http://localhost:4200/`.*

---

## 5. 🧑‍💻 How to Use It

1.  Look at the webpage opened in your browser (`http://localhost:4200`).
2.  **Fill in the Form**:
    *   **Hostname/IP**: The public or local IP address of your Windows machine (e.g., `192.168.1.15`).
    *   **Username**: Your Windows login name.
    *   **Password**: Your Windows login password.
    *   **Domain**: (Optional) If your PC is on a corporate domain.
3.  Click **"Connect"**.
4.  The system will:
    *   Contact the Python Backend.
    *   Create a secure RDP tunnel.
    *   Redirect you to the Guacamole Viewer.
5.  **Success!** You should see your Windows desktop inside the browser.

---

## 6. ❓ Troubleshooting & Common Issues

### "I click Connect but nothing happens / Error 500"
*   **Check Terminal 2 (Backend)**: Is there an error message?
*   **Database Issue**: The Guacamole container might still be starting up. Wait 1 minute and try again.

### "Connection Error / Remote Desktop Server denied access"
*   **Wrong Password/Username**: This is the #1 cause. Double-check your Windows credentials.
*   **Remote Desktop Not Enabled**: On the target Windows PC, go to **Settings > System > Remote Desktop** and ensure it is turned **ON**.

### "Docker command not found"
*   You didn't install Docker Desktop or it's not running. Search "Docker Desktop" in your Start Menu and open it.

### "npm not recognized"
*   You need to install Node.js (see prerequisites).

---

## 7. 📁 File Glossary (For Developers)

*   `docker-compose.yml`: The blueprint that tells Docker how to run the database and Guacamole servers.
*   `prepare.sh`: A script that creates necessary folders (`init`, `record`) and generates the initial database setup file (`initdb.sql`).
*   `backend/main.py`: The Python API code. It has a `/create-connection` endpoint that talks to Guacamole.
*   `frontend/src/app/`: The folder containing the website code (HTML, CSS, TypeScript).
*   `proxy.conf.json`: A configuration file that tells the Frontend how to talk to the Backend safely (solving "CORS" issues).
