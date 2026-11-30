import os, requests

key = os.environ["GEMINI_API_KEY"]
topic = os.environ.get("TOPIC", "Dadi gives funny advice about mobile phones")

prompt = f"""Write a 30-second Instagram Reel script for a funny series about an old woman (Dadi).
Topic: {topic}
Language: simple Roman Urdu.
Format:
HOOK (first 3 seconds):
SCENE 1:
SCENE 2:
SCENE 3:
PUNCHLINE:
CAPTION:
HASHTAGS:"""

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
r = requests.post(
    url,
    headers={"x-goog-api-key": key},
    json={"contents": [{"parts": [{"text": prompt}]}]},
)
r.raise_for_status()
text = r.json()["candidates"][0]["content"]["parts"][0]["text"]

print(text)
with open("script.txt", "w", encoding="utf-8") as f:
    f.write(text)
