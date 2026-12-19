# 직업 지도

직업별 숫자가 담긴 자료가 발표될 때마다 한 편씩 더하는 글 묶음이다. 한 편은 발표 자료 하나만 쓴다.
사이트에서는 태그 `career-map` 글이 `/career-map/` 아래에 쌓이고, 글 본문은 HTML 카드 하나다.

- `wef-2027/`: 세계경제포럼 「미래 일자리 보고서 2027」 158개 직업의 2027~2032년 인원 전망
  - `card.src.html`(스타일·마크업·스크립트) + `wef_roles.json` → `python3 build_card.py` → `card.html`
  - Ghost 글의 HTML 카드에는 `card.html` 내용을 그대로 넣는다.

카드를 만들 때 지킬 것: 스타일은 `.wdmap` 아래로 가두고 id는 `wdm-`로 시작한다. 출처 상자를 맨 위에 둔다.
