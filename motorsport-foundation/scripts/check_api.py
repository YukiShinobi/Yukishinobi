"""Smoke-test a locally running API; exits nonzero on any contract failure."""
import json
from urllib.request import urlopen
from urllib.error import HTTPError

def get(path):
    with urlopen("http://127.0.0.1:5080" + path, timeout=5) as response:
        return json.load(response)

assert get("/health")["status"] == "ok"
assert len(get("/api/laps")) == 2
assert get("/api/laps/1")["lapTimeMs"] == 90123
try:
    get("/api/laps/999")
except HTTPError as error:
    assert error.code == 404
else:
    raise AssertionError("Missing lap must return 404")
print("API smoke checks passed")
