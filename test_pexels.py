# import os
# import requests
# import env_loader  # IMPORTANT: loads .env

# PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

# print("Loaded key:", PEXELS_API_KEY[:10] + "..." if PEXELS_API_KEY else "NOT FOUND")

# url = "https://api.pexels.com/v1/search"
# headers = {"Authorization": PEXELS_API_KEY}
# params = {"query": "college campus", "per_page": 1}

# resp = requests.get(url, headers=headers, params=params)

# print("Status Code:", resp.status_code)
# print("Response:", resp.text[:300])

import env_loader  # this will load your .env
import os
import requests
import io
from PIL import Image

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")
PEXELS_URL = "https://api.pexels.com/v1/search"


def main():
    if not PEXELS_API_KEY:
        print("❌ PEXELS_API_KEY is not set in your .env file.")
        print("➡️ Open .env and add: PEXELS_API_KEY=your_key_here")
        return

    query = "college campus"  # you can change this
    headers = {"Authorization": PEXELS_API_KEY}
    params = {"query": query, "per_page": 1}

    print(f"🔍 Searching Pexels for: {query!r}")
    resp = requests.get(PEXELS_URL, headers=headers, params=params)

    print("HTTP status:", resp.status_code)
    if resp.status_code != 200:
        print("❌ Pexels API error response:")
        print(resp.text)
        return

    data = resp.json()
    photos = data.get("photos", [])
    if not photos:
        print("❌ No photos found for this query.")
        return

    photo = photos[0]
    image_url = photo["src"]["large"]
    print("✅ Got photo:")
    print("   Photographer:", photo["photographer"])
    print("   Image URL   :", image_url)

    # ---- Download the actual image file ----
    img_resp = requests.get(image_url)
    img = Image.open(io.BytesIO(img_resp.content)).convert("RGB")

    # Save to file
    output_path = "pexels_test_image.jpg"
    img.save(output_path)
    print(f"💾 Saved image as: {output_path}")


if __name__ == "__main__":
    main()
