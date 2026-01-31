#!/usr/bin/env python3
"""
Claude 작업 로그 기록 스크립트

사용법:
  python3 log.py "메시지"                    # 기본 (claude 타입)
  python3 log.py "메시지" user               # 사용자 메시지
  python3 log.py "메시지" claude             # Claude 메시지
  python3 log.py "메시지" success            # 완료 메시지
  python3 log.py "메시지" file "URL"         # 파일 링크
"""

import sys
import json
import urllib.request
from datetime import datetime

API_URL = "https://pmai.mycafe24.com/chat_api.php"

def get_time():
    return datetime.now().strftime("%H:%M")

def load_data():
    try:
        req = urllib.request.Request(API_URL)
        with urllib.request.urlopen(req, timeout=10) as res:
            return json.loads(res.read().decode('utf-8'))
    except:
        return {"timeline": []}

def save_data(data):
    try:
        payload = json.dumps(data, ensure_ascii=False).encode('utf-8')
        req = urllib.request.Request(API_URL, data=payload, method='POST')
        req.add_header('Content-Type', 'application/json')
        with urllib.request.urlopen(req, timeout=10) as res:
            return True
    except Exception as e:
        print(f"저장 실패: {e}")
        return False

def log(text, msg_type="claude", link=None):
    names = {
        "user": "User",
        "claude": "Claude",
        "success": "완료",
        "file": "File"
    }

    data = load_data()
    data["timeline"].append({
        "type": msg_type,
        "name": names.get(msg_type, "Claude"),
        "text": text,
        "time": get_time(),
        "link": link
    })

    if save_data(data):
        print(f"[{get_time()}] 로그 기록: {text[:50]}...")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    text = sys.argv[1]
    msg_type = sys.argv[2] if len(sys.argv) > 2 else "claude"
    link = sys.argv[3] if len(sys.argv) > 3 else None

    log(text, msg_type, link)
