#!/usr/bin/env python3
"""Client helper targeting the deployed CloudBase HTTP Gateway endpoint."""
import urllib.request
import json

TCB_ENDPOINT = (
    "https://hello-world-psy-d1fyzp9u12f0d49e-1317538621"
    ".ap-shanghai.app.tcloudbase.com/url_get_users"
)

def fetch_users():
    with urllib.request.urlopen(TCB_ENDPOINT, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    print(fetch_users())
