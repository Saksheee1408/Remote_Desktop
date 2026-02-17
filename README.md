# Remote Desktop Connection Generator

A comprehensive guide to setting up, running, and understanding the Guacamole RDP connection manager. This project provides a secure, modern web interface to access remote Windows computers directly from your browser.

---

## 🏗️ Architecture & Key Solutions
*How we built it and overcame technical hurdles to make it stable.*

### 1. The Components (The "Big 3" Containers)
This project is powered by 3 main Docker containers working together:

#### 1. `guacd` (The Translator)
*   **Role**: This is the heart of the operation. It speaks the native languages of remote computers (RDP for Windows, VNC for Linux, SSH for Servers).
*   **Job**: It translates those complex protocols into a language the web browser can understand. Without this, your browser couldn't talk to a Windows server.

#### 2. `postgres` (The Memory)
*   **Role**: A powerful database.
*   **Job**: It remembers everything—users, connection details, history, and settings. It ensures that when the system restarts, your data isn't lost.

#### 3. `guacamole` (The Web Server)
*   **Role**: The user-facing web application.
*   **Job**: It serves the actual website you see (if you went to port 8080 directly). It talks to the database to check your password and tells `guacd` to start a connection.

---

### Other Parts (Outside Docker)
*   **Backend (Python)**: Controls the show. It tells Guacamole what to do.
*   **Frontend (Angular)**: The pretty interface you actually use.

### 2. Solutions to Technical Challenges
During development, we encountered and solved several critical issues. Here is how the system handles them:

*   **The "Cross-Origin" (CORS) Barrier**: 
    *   *Problem*: The secure Frontend and Backend are separate programs that browsers usually block from talking to each other.
    *   *Solution*: We implemented a **Proxy Configuration** (`proxy.conf.json`). This tricks the browser into seeing them as one unified application, allowing secure communication without complex server changes.

*   **The "500 Internal Error" (Zombie Connections)**:
    *   *Problem*: Guacamole crashes if you try to create a connection with a name that already exists (e.g., "MyServer").
    *   *Solution*: The Backend now autogenerates a **Unique Session ID** (`RDP_UUID`) for every single connection request. This guarantees that every "Connect" click creates a fresh, conflict-free session, eliminating the error completely.

*   **The "Attributes Null" Crash**:
    *   *Problem*: Guacamole strictly requires an "attributes" field in its API payload, even if empty. Missing it causes silent server failures.
    *   *Solution*: We engineered the backend to strictly adhere to the Guacamole Internal API schema, ensuring every request payload is perfectly formatted with all required fields initialized.

---

## 🛠️ Prerequisites
To run this project, you need:
1.  **Docker Desktop**: Running in the background.
2.  **Node.js (v18+)**: For the frontend.
3.  **Python (v3.10+)**: For the backend.

---

## 🚀 Setup & Installation (Step-by-Step)

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/guacamole-remote-generator.git
cd guacamole-remote-generator
```

### Step 2: Initialize Infrastructure
This sets up the database and Guacamole engine.
```bash
./prepare.sh
docker compose up -d
```
*Wait ~60 seconds for the database to start.*

### Step 3: Setup Backend
Open a newly terminal for the backend.
```bash
cd backend
pip install -r requirements.txt
```

### Step 4: Setup Frontend
Open a new terminal for the frontend.
```bash
cd frontend
npm install
```

---

## ▶️ Running the Application
You must keep these **3 terminals running** side-by-side.

**Terminal 1: Docker (Infrastructure)**
```bash
docker compose up
```

**Terminal 2: Backend (API)**
```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
*Wait for "Application startup complete".*

**Terminal 3: Frontend (UI)**
```bash
npx ng serve --proxy-config proxy.conf.json --open
```
*Your browser should open automatically. It will likely be at http://localhost:55487/ (or http://localhost:4200/ if available).*

---

## 🔌 RDP Connection Details Guide
To connect to a remote machine, you need specific details. Here is how to find them.

### 1. The Required Parameters
When connecting, the system configures these settings for you:
```json
"parameters": {
  "hostname": "VM_PUBLIC_IP",     // The IP Address
  "port": "3389",                 // RDP Port
  "username": "mayurpatil",       // Your Username
  "password": "********",         // Your Password
  "domain": "testmachine-sak",    // The Domain/PC Name
  "security": "nla",              // Network Level Authentication (Safer)
  "ignore-cert": "true",          // Trust Self-Signed Certificates
  "color-depth": "32",            // High Quality Colors
  "resize-method": "display-update" // Auto-resize screen
}
```

### 2. How to Find Your Domain & Username
Run this command **on the remote Windows computer** (Command Prompt/PowerShell):
```cmd
whoami
```
**Output Example**: `testmachine-sak\mayurpatil`
*   **Domain**: `testmachine-sak` (First part)
*   **Username**: `mayurpatil` (Second part)

### 3. Connection Troubleshooting
*   **"Remote Desktop Server has denied access" (Red Bar)**: 
    *   **Cause**: Wrong Username or Password. the Windows Server rejected your login.
    *   **Fix 1**: Check for typos.
    *   **Fix 2**: If you entered the Domain in the "Domain" box, **DO NOT** type it again in the Username box (e.g. Username should be just `mayurpatil`, not `domain\mayurpatil`).
    *   **Fix 3**: ensure the user account is in the "Remote Desktop Users" group on the Windows PC.

*   **"Log Failed" / 400 Error**:
    *   This is typically the same as above (Access Denied).

*   **"target-densitydpi" Warning**:
    *   **Ignore this**. It is a harmless browser warning and does *not* affect your connection.

*   **Black Screen**: Ensure the remote PC allows Remote Desktop connections (Settings > System > Remote Desktop > "On").
