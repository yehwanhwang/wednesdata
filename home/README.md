# 웬즈데이터 홈

www.wednesdata.com 첫 화면입니다. 내용은 Ghost가 아니라 여기에 두어, Ghost 페이지를 고치지 않고 커밋 하나로 바꿀 수 있습니다.

| 파일 | 내용 |
|---|---|
| `home.html` | 홈 본문(히어로와 예시 카드, 처음이라면 이 글부터, 메일 소개, 광고). 모두 고정 문구입니다 |
| `cards/` | 서비스 소개·광고 문의 페이지의 Ghost HTML 카드 사본(아래 '서비스 소개·광고 문의 페이지') |
| `home.css` | 스타일. 모두 `#wednesdata-home` 아래로 한정하고, Ghost 페이지 틀(제목 숨김, 전체 폭, 메뉴 아래 선)만 따로 덮어씁니다 |
| `home.js` | `home.html`을 불러와 넣고, 구독 폼을 히어로로 옮기고, 그림 주소를 이 폴더로 맞춥니다. 피드는 읽지 않습니다 |

| `hero/` | 예전 히어로 카드 그림. 지금 카드는 `home.html` 안의 글자와 SVG로 그리므로 쓰지 않습니다 |

이 파일들은 Ghost 페이지가 주소로 불러 씁니다. 옮기거나 이름을 바꾸려면 Ghost Home 페이지도 함께 고치세요.
'처음이라면 이 글부터'는 처음 온 독자에게 권하는 지난 호를 고정해 둔 목록입니다(지금 다섯 편, 제목에는 편수를 쓰지 않습니다). 새 호가 나와도 바뀌지 않습니다. 각 줄의 제목과 자료 이름은 그 글의 Ghost 제목(콜론 앞뒤)을 그대로 옮긴 것이니, Ghost에서 제목을 고치면 여기도 같이 고칩니다. 글을 바꿀 때는 `home.html`의 `.wd-picks` 목록을 고칩니다. 제목은 중간 굵기(500)로 둡니다. 긴 제목 여러 줄을 굵게 두면 까만 덩어리로 보여 읽히지 않습니다. '뉴스레터 전체 보기'는 PC에서는 제목 오른쪽, 휴대폰에서는 목록 아래에 나옵니다.

히어로 카드는 특정 호에 묶이지 않은 예시 한 장입니다(미국 개발자 채용 공고 가운데 신입 자리 4.5%). 그림 파일이 아니라 `home.html` 안의 글자와 SVG 두 개(칸 100개짜리 격자)로 그립니다. 그림 속 글자가 화면 폭에 따라 커져 홈의 제목보다 커 보이는 일을 막기 위해서입니다. 숫자를 바꾸려면 글자와 함께 노란 칸 수(`<use>` 줄 수와 끝의 작은 `<svg>` 폭: 칸 하나가 12, 칸 사이가 2)를 고칩니다. 손글씨 줄의 글자를 바꾸면 `home.css` 맨 위 글꼴 주소의 `text=`에도 그 글자를 넣습니다.

## 글자 크기

홈의 글자 크기는 다섯 가지뿐이고, `home.css`의 `--wd-*` 값으로 한곳에서 정합니다. 새 요소도 이 가운데 하나를 쓰고, 사이 크기를 새로 만들지 않습니다.

| 이름 | PC | 휴대폰(767px 이하) | 쓰는 곳 |
|---|---|---|---|
| `--wd-display` | 54px | 34px | 큰 제목(h1) |
| `--wd-heading` | 30px | 24px | 섹션 제목(h2), 카드의 '신입 자리는 4.5%', 손글씨 줄 |
| `--wd-title` | 20px | 18px | 한 줄 소개, 히어로 설명, 글 제목, 칸 제목, 광고 문구, 카드의 숫자 |
| `--wd-body` | 16px | 16px | 본문, 버튼, 입력 칸 |
| `--wd-small` | 14px | 14px | 자료 이름, 안내 문구, 라벨 |

## 서비스 소개·광고 문의 페이지

`/about/`, `/contact-us/`는 홈과 서식(글자 크기 다섯 가지, 색, 노란 선, 회색 상자)만 같이 쓰고 구성은 다릅니다. 홈의 큰 히어로 대신 제목과 한 줄 소개만 있는 낮은 띠로 시작하고, 구역은 흰 바탕에 이어 씁니다. 홈은 구독을 권하는 화면이고 두 페이지는 읽고 문의하는 화면이라서입니다.

- 본문은 저장소가 아니라 각 Ghost 페이지의 HTML 카드 안에 그대로 있습니다(검색 엔진이 읽을 수 있고, 문구를 Ghost에서 바로 고칠 수 있게). `home.js`는 쓰지 않고 `home.css`만 불러옵니다. 카드의 맨 바깥은 `<div id="wednesdata-home" class="wd-page" data-ready>`입니다.
- `cards/about.html`, `cards/contact.html`은 그 카드에 넣은 내용의 사본입니다. Ghost에서 문구를 고치면 여기도 맞춥니다.
- Ghost 페이지 설정: 대표 이미지 없음, 제목은 `home.css`가 숨깁니다(카드 안의 `h1`이 제목).
- 서비스 소개의 구독 폼(`data-members-form`)과 광고 문의의 문의 폼(Formspree)은 처음부터 카드 안에 있으므로 옮길 필요가 없습니다.
- `home.css`를 고친 뒤 두 페이지에 바로 보이게 하려면 카드의 `home.css?v=3` 숫자를 올립니다.

## Ghost에서 쓰는 방법

slug가 `home`인 Ghost 페이지(제목·대표 이미지 표시 끔)에 HTML 카드 하나만 둡니다.

```html
<link rel="stylesheet" href="https://yehwanhwang.github.io/wednesdata/home/home.css">
<div id="wednesdata-home" data-lang="ko">
<form class="wd-form" data-members-form>
<div class="wd-form-row">
<input class="wd-input" type="email" name="email" placeholder="이메일 주소" aria-label="이메일 주소" autocomplete="email" required data-members-email>
<button class="wd-btn wd-btn-accent" type="submit"><span class="wd-btn-idle">무료로 구독하기</span><span class="wd-btn-busy">보내는 중…</span></button>
</div>
<p class="wd-form-note">언제든 해지할 수 있습니다</p>
<p class="wd-form-success">메일함을 확인해 주세요. 가입을 마치는 링크를 보냈습니다.</p>
<p class="wd-form-error" data-members-error></p>
</form>
</div>
<script src="https://yehwanhwang.github.io/wednesdata/home/home.js" defer></script>
```

구독 폼은 이 카드 안에 있어야 합니다. Ghost의 Portal은 페이지가 처음 열릴 때 있던 `data-members-form` 폼에만 가입 처리를 붙이므로, 나중에 `home.html`로 넣은 폼은 작동하지 않습니다. `home.js`는 이 폼을 지우지 않고 히어로의 `[data-signup]` 자리로 옮깁니다. 폼 문구를 바꾸려면 Ghost Home 페이지를 고치세요.

`routes.yaml`은 루트 주소를 이 페이지로 연결합니다. 주소는 `/` 그대로이고 `/home/`은 `/`로 넘어갑니다.

```yaml
routes:
  /:
    data: page.home
    template: page
  /blog/:
    controller: channel
    filter: tag:-data
  /featured/:
    controller: channel
    filter: 'featured:true+primary_tag:newsletter'
  /newsletter/:
    controller: channel
    filter: tag:newsletter
    data: tag.newsletter
    template: tag
  /note/:
    controller: channel
    filter: tag:note
    data: tag.note
    template: tag

collections:
  /:
    permalink: /{slug}/
    template: index
    filter: tag:-data
  /data/:
    permalink: /data/{slug}/
    template: tag
    filter: tag:data
    data: tag.data

taxonomies:
  tag: /tag/{slug}/
  author: /author/{slug}/
```

- `/blog/`: 전체 글 목록(데이터 글 제외). `home.html`을 못 불러올 때 나오는 "전체 글 보기"가 엽니다.
- `/featured/`: Featured를 켠 뉴스레터(매주 발행호) 목록과 RSS. 지금 홈은 이 피드를 읽지 않습니다.
- `/newsletter/`, `/note/`, `/data/`: 태그 제목과 설명이 나오는 목록이고, `/tag/newsletter/` 같은 태그 주소는 이리로 넘어갑니다.
