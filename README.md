## Extremely simple comment API

Two endpoints:

- `PUT /save` with JSON body `{"code":"xxx","comment":"word1 word2"}`
- `GET /get?code=xxx` returns `{"code":"xxx","comment":"word1 word2"}`

### Run locally

```bash
sudo apt update
sudo apt install -y python3-pip python3-venv

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000
```

### Example requests

```bash
curl -X PUT "http://127.0.0.1:8000/save" \
  -H "Content-Type: application/json" \
  -d '{"code":"xxx","comment":"word1 word2"}'
```

```bash
curl "http://127.0.0.1:8000/get?code=xxx"
```

### Notes

- Data is persisted in a local SQLite file `comments.db` in this folder.
