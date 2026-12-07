import json, os, pathlib, time, urllib.request

BASE = os.environ["LLM_BASE_URL"]
KEY = os.environ["LLM_API_KEY"]
MODEL = os.environ.get("LLM_MODEL", "invoice-extract")


def extract(text: str) -> dict:
    body = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": "Extract supplier, invoice_number, "
                       "issue_date and gross_total as JSON:\n" + text}]}).encode()
    req = urllib.request.Request(BASE + "/chat/completions", data=body, headers={
        "Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    return json.loads(json.load(urllib.request.urlopen(req, timeout=120))["choices"][0]["message"]["content"])


while True:
    for f in pathlib.Path("/out").glob("*.txt"):
        f.with_suffix(".json").write_text(json.dumps(extract(f.read_text())))
        f.unlink()
    time.sleep(10)
