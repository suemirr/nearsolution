# 인천공항 스마트 화물터미널 화면 목업 (최종)

20개 화면, 1920×1080 고정. `index.html`에서 전체 화면으로 이동합니다.

- 좌측 메뉴(220px, Hanjin Dark Blue `#051469`), 흰 카드 레이아웃, 배경 `#F4F5F7`
- 강조 파랑 `#1E64DC`, 본문 `#16181D`, 보조 `#6B6F7B`, 선 `#E3E5EC` (asianaidt.com 실측값 기준)
- 글자 크기 13~40px 범위로 통일, 차트 글자 12~13px 고정
- 각 행의 카드 하단 정렬, 마지막 행은 화면 하단(1058px)까지 채움
- 글꼴 Pretendard Variable (`assets/fonts`). 아시아나IDT 전용 서체 Hanjin은 라이선스 문제로 미사용

생성 방법: `_source/*.dc.html` → `convert_dc.py` → `restyle_final.py <in> <out>` → `node finalize.js <out> write`
- 카드 안 빈 공간은 `finalize.js`가 채움: 그래프 세로 확대(최대 1.65배, 글자·점은 비율 보정), 표 행 높이, 목록 간격
