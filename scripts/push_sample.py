"""Send a fictional listing to a running local board."""
import json
import os
from urllib.request import Request, urlopen

from dotenv import load_dotenv

load_dotenv()
payload = {"source": "Demo pipeline", "jobs": [{"position": "Data Curator", "company": "Fictional Lab", "summary": "Curate synthetic research datasets."}]}
if __name__ == "__main__":
    request = Request("http://127.0.0.1:8000/api/ingest/batch", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json", "X-Ingest-API-Key": os.environ["INGEST_API_KEY"]})
    with urlopen(request, timeout=10) as response:
        print(response.read().decode())
