# 또래 100명

나이와 성별을 고르고 또래 100명이 어떻게 사는지 먼저 짐작해 본 뒤, 실제 통계와 내 자리를 카드로 받는 도구입니다. 이름과 주소는 가칭이고, 지금은 1편(결혼) 시안입니다.

| 파일 | 내용 |
|---|---|
| `peers.js` | 화면 전부와 숫자. 나이·성별 고르기 → 문제 세 개(짐작 → 100칸으로 답 보기) → 내 상황 고르기 → 결과 카드(이미지 저장, 링크 복사) |
| `peers.css` | 스타일. 모두 `#wednesdata-peers` 아래로 한정하고, Ghost 페이지 틀(제목 숨김, 전체 폭)만 따로 덮어씁니다 |
| `index.html` | 미리보기 전용 페이지(검색 제외). Ghost 밖이라 구독 폼은 작동하지 않습니다 |

## 숫자

국가데이터처 「2025 인구주택총조사 결과(표본조사)」(2026년 11월 24일 발표)의 성별·5세 단위 미혼 비중과 결혼 계획·의향, 10세 단위 과거 미혼 비중입니다. 값은 데이터 포스트 [성·연령별 미혼 비중·결혼 의향 데이터](https://www.wednesdata.com/data/korea-never-married-marriage-intention-2000-2025/)의 엑셀에서 그대로 옮겼습니다. `peers.js`의 숫자를 고치려면 데이터 포스트의 엑셀을 먼저 고칩니다.

- 세 번째 문제의 과거 연도는 보도자료 그림에 값이 표시된 가장 이른 해입니다(대부분 2000년, 40대 여자는 2010년, 50대는 2015년).
- 결과 카드의 세 묶음은 미혼 비중을 반올림한 수에서 '미혼 × 결혼할 생각 있음'을 반올림해 빼는 방식으로 나눠, 첫 문제의 답과 합이 맞습니다. 그래서 엑셀의 100명당 열과 1명 다른 나이대가 있습니다.

## 남기는 기록

고른 나이·성별·상황은 저장하거나 보내지 않습니다. 사이트의 Google 애널리틱스가 있으면 익명 이벤트만 보냅니다: `peers_start`, `peers_guess`(문제 이름, 짐작한 수, 답과의 차이), `peers_finish`, `peers_share`(이미지 또는 링크).

## Ghost에서 쓰는 방법

홈과 같은 방식입니다. Ghost 페이지(제목·대표 이미지 표시 끔)에 HTML 카드 하나만 둡니다. 구독 폼은 이 카드 안에 있어야 Portal이 가입 처리를 붙이고, `peers.js`가 결과 카드 아래로 옮깁니다.

```html
<link rel="stylesheet" href="https://yehwanhwang.github.io/wednesdata/peers/peers.css">
<div id="wednesdata-peers" data-lang="ko">
<form class="wd-form" data-members-form>
<div class="wd-form-row">
<input class="wd-input" type="email" name="email" placeholder="이메일 주소" aria-label="이메일 주소" autocomplete="email" required data-members-email>
<button class="wd-btn" type="submit"><span class="wd-btn-idle">무료로 구독하기</span><span class="wd-btn-busy">보내는 중…</span></button>
</div>
<p class="wd-form-note">언제든 해지할 수 있습니다</p>
<p class="wd-form-success">메일함을 확인해 주세요. 가입을 마치는 링크를 보냈습니다.</p>
<p class="wd-form-error" data-members-error></p>
</form>
</div>
<script src="https://yehwanhwang.github.io/wednesdata/peers/peers.js" defer></script>
```

`main`에 들어간 것은 바로 공개되므로 브랜치에서 고친 뒤 PR로 병합합니다.
