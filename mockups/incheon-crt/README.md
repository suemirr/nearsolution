# 인천공항 스마트 화물터미널 화면 목업 (20종)

브라우저에서 `index.html`을 열면 20개 화면 목록이 나오고, 각 화면의 좌측 메뉴와 링크로 서로 이동할 수 있습니다. 1920×1080 화면 기준이며 모든 수치는 예시 데이터입니다.

- 원본: Claude 디자인 캔버스 아티팩트 "인천공항 CRT·RMS BI·대시보드 샘플 20종" (버전 1797262599-d4ba, 2026-12-15 가져옴)
- `_source/`: 캔버스 원본 파일(.dc.html, canvas.json). 원본이 바뀌면 `python3 mockups/convert_dc.py mockups/incheon-crt/_source mockups/incheon-crt`로 다시 변환합니다.
- 글꼴: Pretendard(가변, OFL)를 `assets/fonts/`에 포함해 오프라인에서도 같은 모습으로 보입니다.
- `incheon-crt-mockup.pdf`: 20개 화면을 1920×1080 동일 규격으로 출력한 검토용 PDF

## v2 디자인 개편 (2026-12-15)
표현 항목과 데이터는 그대로 두고 디자인만 바꿨습니다. 변환 규칙은 `mockups/restyle.py`에 있습니다 (`_source` → `convert_dc.py` → `restyle.py` 순서로 재생성).
- 배경: 본문 흰색, 좌측 메뉴 짙은 남색(#0F172A), 선택 메뉴는 둥근 강조
- 글꼴: IBM Plex Sans KR + Barlow Condensed(숫자) → Pretendard 하나로 통일, 숫자는 고정폭 숫자
- 색: 주색 파랑 #2563EB, 강조 주황 #F59E0B, 경고 빨강 #DC2626, 회색 계열 slate 톤, 히트맵 파랑 5단계
- 글자 크기: 12종 안팎이던 크기를 12·13·14·15·16·18·24·30·32·40·56px 체계로 정리 (큰 숫자 46/84px → 40/56px)
- 카드 모서리 10px, 버튼 6px, 차트 격자선 연하게, 표 머리줄 선 연하게
