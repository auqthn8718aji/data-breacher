from datetime import datetime, timezone

from flask import Flask, Response, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest


app = Flask(__name__)

ctr = Counter(
    "log_attempts",
    "licznik ile sprawdzen zostalo pobranych z pamieci redisa a ile z bazy",
    ["found"],
)

@app.post("/log")
def log_attempt():
    data = request.get_json(silent=True) or {}
    found = bool(data.get("found"))
    # Tylko metadane próby - usługa log nie dostaje pełnego skrótu, hasła ani dostępu do bazy
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": found,
    }
    ctr.labels(found="true" if found else "false").inc()
    print(f"log: {entry}", flush=True)
    return jsonify({"status": "logged"}), 201

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), headers={"Content-Type": CONTENT_TYPE_LATEST})