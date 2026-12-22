# 직함 찾기 중계 서버

일자리 전망 검색창이 사전에서 못 찾은 직함을 클로드(`claude-haiku-5-5`)에게 물어 158개 직업 가운데 가까운 것을 최대 3개 돌려줍니다. API 키를 공개 페이지에 둘 수 없어서 따로 있는 Cloudflare Worker입니다.

- `https://www.wednesdata.com`에서 온 요청만 받고, 한 곳에서 1분에 약 20번까지 받습니다.
- 한 번 물은 직함의 답은 저장해 두고 다시 묻지 않습니다.
- 클로드를 부르는 횟수는 하루 1,000번까지입니다(`wrangler.jsonc`의 `DAILY_LIMIT`, UTC 기준). 넘으면 검색창은 '찾지 못했습니다' 안내로 돌아갑니다.
- 저장하는 것은 직함과 답뿐입니다. 방문자 정보는 저장하지 않습니다.

## 배포

1. Cloudflare 대시보드 → Workers & Pages → Create application → GitHub에서 이 저장소를 고릅니다.
2. 프로젝트 이름은 `wednesdata-job-match`, Root directory는 `worker/job-match`로 두고 Save and Deploy를 누릅니다.
3. 만들어진 Worker의 Settings → Variables and Secrets에 `ANTHROPIC_API_KEY`를 Secret으로 넣습니다. 저장소나 코드에는 적지 않습니다.
4. Worker 주소(`https://wednesdata-job-match.….workers.dev`)를 `home/job-search/job-search.js`의 `ASK`에 넣습니다.

이후 `main`에 병합되면 자동으로 다시 배포됩니다. `home/job-search/jobs.json`이 바뀌어도 다시 배포해야 직업 목록이 맞습니다.

목록이나 프롬프트를 크게 바꾸면 저장해 둔 답이 옛것일 수 있습니다. `src/index.js`의 `getByName("all")` 이름을 바꾸면 빈 저장소에서 다시 시작합니다.

## 확인

`npm test`는 입력을 거르는 규칙을 봅니다. `npx wrangler dev`로 로컬에서 돌릴 때는 키를 `.dev.vars`에 둡니다(저장소에 올라가지 않음).
