import requests

URL = "http://127.0.0.1:8000"
usr = input("Name: ").strip() or "anon"

while True:
    text = input("> ").strip()
    if text == "/quit":
        break
    if text == "/sync":
        for m in requests.get(f"{URL}/messages", timeout=5).json():
            print(f"{m['user']}: {m['text']}")
        continue

    requests.post(f"{URL}/send", json={"user": usr, "text": text}, timeout=5)
    for m in requests.get(f"{URL}/messages", timeout=5).json()[-3:]:
        print(f"{m['user']}: {m['text']}")