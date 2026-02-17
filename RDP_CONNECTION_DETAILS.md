# RDP Connection Details & Setup

This document explains exactly what information you need to connect to a Windows Computer (Server or PC) and how to find it.

## 1. The Necessary Parameters
To successfully connect, our system needs the following "ingredients". 

```json
"parameters": {
  "hostname": "VM_PUBLIC_IP",     // The Address of the computer
  "port": "3389",                 // The Door we knock on (Default is 3389)
  "username": "mayurpatil",       // Your Login Name
  "password": "********",         // Your Login Password
  "domain": "testmachine-sak",    // The Computer Name or Network Domain
  "security": "nla",              // The Security Protocol (Network Level Authentication)
  "ignore-cert": "true",          // Trust the server even if it doesn't have a verified ID card
  "color-depth": "32",            // Quality of the screen colors
  "resize-method": "display-update" // Allows the screen to change size automatically
}
```

---

## 2. How to Find these Details

You need to run these commands **on the Windows Computer you want to connect TO**.

### Step A: Find your Username and Domain
1. Open **Command Prompt** or **PowerShell** on the remote computer.
2. Run the following command:
   ```cmd
   whoami
   ```
3. The result will look like this:
   ```
   testmachine-sak\mayurpatil
   ```
   
   *   **The First Part** (before the `\`): This is your **DOMAIN**.
       *   *Example*: `testmachine-sak`
   *   **The Second Part** (after the `\`): This is your **USERNAME**.
       *   *Example*: `mayurpatil`

### Step B: Find your IP Address (Hostname)
1. In the same Command Prompt, run:
   ```cmd
   ipconfig
   ```
2. Look for **IPv4 Address**.
   *   *Example*: `192.168.1.5` (Local Network) or `20.115.x.x` (Public Cloud IP).
   *   Use the Public IP if you are connecting from outside the network.

---

## 3. Why are "Security" and "Ignore-Cert" important?

*   **`security`: "nla"**: This stands for "Network Level Authentication". It is the standard security setting for modern Windows computers. It checks your password *before* showing you the login screen, which is much safer.
*   **`ignore-cert`: "true"**: Most private servers have a "Self-Signed Certificate" (like a homemade ID card). Browsers don't trust these by default and will block the connection. Setting this to `true` tells the system: "It's okay, I know this computer, trust its ID."

---

## 4. Troubleshooting Common Issues

*   **"Login Failed"**: You likely typed the wrong Password, or you mixed up the Domain and Username. 
    *   *Correct*: Domain = `testmachine-sak`, Username = `mayurpatil`
*   **"Connection Timeout"**: The IP address is wrong, or the computer is turned off.
*   **"Remote Desktop is Disabled"**: 
    *   On the remote computer, go to **Settings > System > Remote Desktop**.
    *   Make sure "Enable Remote Desktop" is switch **ON**.
