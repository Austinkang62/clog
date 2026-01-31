# 클로그 (Claude Log)

Claude 작업을 실시간으로 기록하고 확인하는 대시보드 시스템

## 미리보기
- 대시보드: https://pmai.mycafe24.com/claude_log.html

## 빠른 시작

### 1. 서버 설정 (한 번만)
`chat_api.php`를 웹 서버에 업로드

### 2. 로컬 설정
```bash
# log.py 다운로드
curl -O https://raw.githubusercontent.com/YOUR_REPO/clog/main/log.py

# API URL 수정 (본인 서버 주소로)
# log.py 파일 내 API_URL 변경
```

### 3. 사용법
```bash
# 기본 메시지
python3 log.py "작업 내용"

# 타입 지정
python3 log.py "메시지" claude    # Claude 응답
python3 log.py "메시지" user      # 사용자 요청
python3 log.py "메시지" success   # 완료
python3 log.py "메시지" file "URL" # 파일 링크
```

## 파일 구조
```
├── chat_api.php      # 서버 API (데이터 저장/조회)
├── claude_log.html   # 대시보드 UI
├── log.py            # 로그 전송 스크립트
├── CLAUDE.md         # Claude 작업 규칙
└── README.md         # 이 파일
```

## Claude 설정 (CLAUDE.md)
Claude가 응답할 때마다 자동으로 로그를 기록하도록 규칙 설정:
```bash
python3 log.py "응답 내용 요약" claude
```

## 라이선스
MIT
