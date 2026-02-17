from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI()

GUAC_URL = "http://localhost:8080/guacamole"
GUAC_USER = "guacadmin"
GUAC_PASS = "guacadmin"
DATASOURCE = "postgresql"


class RDPRequest(BaseModel):
    ip: str
    username: str
    password: str
    domain: str | None = None


def get_token():
    r = requests.post(
        f"{GUAC_URL}/api/tokens",
        data={"username": GUAC_USER, "password": GUAC_PASS},
    )
    if r.status_code != 200:
        print(f"Error getting token: {r.status_code} {r.text}")
        raise HTTPException(status_code=401, detail="Guacamole auth failed")
    return r.json()["authToken"]


def find_existing_connection(token: str, name: str):
    headers = {"Guacamole-Token": token}
    r = requests.get(
        f"{GUAC_URL}/api/session/data/{DATASOURCE}/connections",
        headers=headers,
    )

    if r.status_code != 200:
        raise HTTPException(status_code=403, detail=r.text)

    for cid, conn in r.json().items():
        if conn["name"] == name:
            return cid

    return None


@app.post("/create-connection")
def create_connection(data: RDPRequest):
    try:
        token = get_token()
        headers = {"Guacamole-Token": token}

        # Use unique name to ensure creation always succeeds (avoids 500 error on duplicates)
        import uuid
        connection_name = f"RDP_{uuid.uuid4()}"

        # 1️⃣ Existing connection (Will likely be None due to unique name, which is good)
        existing_id = find_existing_connection(token, connection_name)
        if existing_id:
            return {
                "message": "Connection already exists",
                "redirect_url": f"{GUAC_URL}/#/client/{existing_id}",
            }

        # 2️⃣ Create connection
        # Hardcoded parameters as per original working state
        rdp_params = {
            "hostname": data.ip,
            "port": "3389",
            "username": data.username,
            "password": data.password,
            "security": "any",
            "ignore-cert": "true",
            "color-depth": "32",
            "resize-method": "display-update", # Allow browser resizing
        }
        
        if data.domain:
            rdp_params["domain"] = data.domain

        # DEBUG: Log parameters to help user verify inputs
        print("--- CREATING CONNECTION ---")
        print(f"Host: {rdp_params['hostname']}")
        print(f"User: {rdp_params['username']}")
        print(f"Domain: {rdp_params.get('domain', '(None)')}")
        print("---------------------------")

        payload = {
            "name": connection_name,
            "protocol": "rdp",
            "parameters": rdp_params,
            "attributes": {}
        }

        r = requests.post(
            f"{GUAC_URL}/api/session/data/{DATASOURCE}/connections",
            headers=headers,
            json=payload,
        )

        if r.status_code != 200:
            print(f"Error creating connection: {r.status_code} {r.text}")
            raise HTTPException(status_code=500, detail=r.text)

        connection_id = r.json()["identifier"]

        return {
            "message": "Connection created",
            "redirect_url": f"{GUAC_URL}/#/client/{connection_id}",
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
