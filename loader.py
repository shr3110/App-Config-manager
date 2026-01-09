import json
import os
from dotenv import load_dotenv
from core.settings import AppSettings

load_dotenv()

def load_settings():
    with open("config/default.json") as f:
        data = json.load(f)

    app_name = os.getenv("APP_NAME", data["APP_NAME"])
    debug = os.getenv("DEBUG", str(data["DEBUG"])).lower() == "true"
    port = int(os.getenv("PORT", data["PORT"]))

    return AppSettings(app_name, debug, port)
