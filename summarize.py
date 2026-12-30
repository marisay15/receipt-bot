import os
import sys
import json
import requests
from google import genai
from PIL import Image

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
webhook_url = os.environ["DISCORD_WEBHOOK_URL"]

image_path = sys.argv[1]
img = Image.open(image_path)

prompt = """
Extract the details from this vehicle modification receipt screenshot ('Resi Modifikasi') into a clean summary:
- **Customer:**
- **Plate (Plat):**
- **Status (Terpasang):**
- **Upgrades (exclude $0 Stock items):** (bulleted list with prices)
- **Total:**
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[img, prompt]
)

filename = os.path.basename(image_path)

payload = {
    "embeds": [
        {
            "title": f"🧾 Resi Modifikasi: {filename}",
            "description": response.text,
            "color": 3066993,
            "image": {"url": f"attachment://{filename}"}
        }
    ]
}

with open(image_path, "rb") as img_file:
    res = requests.post(
        webhook_url,
        data={"payload_json": json.dumps(payload)},
        files={"file": (filename, img_file)}
    )
    res.raise_for_status()
