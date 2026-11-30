# -*- coding: utf-8 -*-
"""GitHub About(Description·Website·Topics) 일회성 설정 스크립트.

사용: TOKEN=<github token> .venv/Scripts/python.exe docs/tools/set_about.py
"""
import json
import os
import urllib.request

token = os.environ["TOKEN"]


def call(method: str, url: str, payload: dict) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=utf-8",
            "Accept": "application/vnd.github+json",
            "User-Agent": "devin",
        },
    )
    return json.load(urllib.request.urlopen(req))


r = call(
    "PATCH",
    "https://api.github.com/repos/fsclass-n/nomadpick",
    {
        "description": "3개 여행사 특가를 Playwright RPA로 자동 수집·정제하고 취향 기반으로 추천하는 풀스택 웹 플랫폼",
        "homepage": "https://fsclass-n.github.io/nomadpick/",
    },
)
print("desc:", r["description"], "| homepage:", r["homepage"])
