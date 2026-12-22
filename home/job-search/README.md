# 일자리 전망 직업 검색창

`/job-outlook/wef-2027…` 글(직업 158쪽과 전체 목록)의 대표 이미지 바로 아래에 '내 직업은 어떨까?' 검색창을 넣습니다. Ghost 검색은 글 제목과 발췌문에 있는 말만 찾아서, '마케터'나 '백엔드 개발자'처럼 보고서의 직업 이름과 다른 직함은 찾지 못합니다. 이 검색창은 실제로 쓰는 직함을 보고서의 직업에 이어 줍니다.

| 파일 | 내용 |
|---|---|
| `job-search.js` | 검색창과 찾는 규칙. 스타일도 안에 있습니다 |
| `terms.txt` | 직함 사전. 사람이 고치는 파일입니다 |
| `jobs.json` | `build.py`가 만든 파일. 직접 고치지 않습니다 |
| `build.py` | `terms.txt`와 직업 자료를 합쳐 `jobs.json`을 만듭니다 |

Ghost 관리자 Settings → Code injection → Site footer 맨 끝에 한 줄을 넣어 켭니다. 이 줄을 지우면 꺼집니다.

```html
<script src="https://yehwanhwang.github.io/wednesdata/home/job-search/job-search.js" defer></script>
```

## 사전 고치기

`직함, 직함 = 번호`는 보고서의 직업과 같은 일, `~`는 보고서에 따로 없어 가까운 직업으로 안내할 때, `!`는 가까운 직업도 없을 때 씁니다. 번호는 보고서 Figure 2.2의 순서(1~158)입니다. 고친 뒤 `build.py`를 돌립니다.

## 로그

GA4에 이벤트 두 가지가 남습니다. 입력이 1.5초 멈추면 `job_search`(`search_term`, `match`), 결과를 누르면 `job_search_click`(`job`까지)입니다. `match`는 `same`(같은 일), `typing`(이름 일부), `near`(가까운 직업), `maybe`(비슷한 이름), `none`(가까운 직업 없음), `miss`(못 찾음), `claude`(클로드가 고름), `typo`(오타를 바로잡음)입니다. `miss`, `none`, `claude`는 사전을 채울 목록이고, `job_search`는 있는데 `job_search_click`이 없으면 결과를 보고도 누르지 않은 검색입니다. 보고서에서 낱말별로 보려면 `search_term`과 `match`를 맞춤 측정기준으로 등록해야 합니다.

직함을 직업에 이은 것은 웬즈데이터의 판단이고 보고서의 분류가 아닙니다.

## 클로드 연결

사전에서 뚜렷한 답을 못 찾은 직함(`miss`, `maybe`)만 [`worker/job-match`](../../worker/job-match/README.md)의 중계 서버에 물어봅니다. 서버 주소는 `job-search.js` 위쪽의 `ASK`이고, 비워 두면 묻지 않습니다. 서버가 답하지 않으면 원래의 '찾지 못했습니다' 안내가 그대로 나옵니다.

## 공유 칸

직업 쪽 158개에는 '비슷한 직업' 목록 다음에 "내 직업은 대규모 채용 중이래요" 같은 공유 칸이 나옵니다. 판정이 이름인 인재 쟁탈전·채용 한파·채용 빙하기는 "내 직업에 채용 한파가 온대요"처럼 풀어 씁니다(`share()`의 `says`). 휴대폰에서는 기본 공유 창(고른 앱이 열림)과 링크 복사, PC와 공유 창이 없는 앱 안 브라우저에서는 링크 복사와 링크드인 버튼이 나옵니다. 공유 창과 PC의 링크드인 글쓰기 창에는 글이 채워집니다. 링크드인에 글을 채우는 주소(`feed/?shareActive=true&text=`)는 공식 문서에 없는 방식이라, 어느 날 글이 비어 나오면 `share-offsite` 주소로 바꾸면 됩니다. 공유한 주소에는 `?ref=share`가 붙고, 누르면 GA4에 `share`(`method`, `item_id`는 직업 이름)가 남습니다.
