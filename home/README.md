# 웬즈데이터 홈

www.wednesdata.com 첫 화면입니다. 내용은 Ghost가 아니라 여기에 두어, Ghost 페이지를 고치지 않고 커밋 하나로 바꿀 수 있습니다.

| 파일 | 내용 |
|---|---|
| `home.html` | 홈 본문(히어로와 예시 카드, 처음이라면 이 다섯 편부터, 메일 소개, 협업). 모두 고정 문구입니다 |
| `home.css` | 스타일. 모두 `#wednesdata-home` 아래로 한정하고, Ghost 페이지 틀(제목 숨김, 전체 폭, 메뉴 아래 선)만 따로 덮어씁니다 |
| `home.js` | `home.html`을 불러와 넣고, 구독 폼을 히어로로 옮기고, 그림 주소를 이 폴더로 맞춥니다. 피드는 읽지 않습니다 |

| `hero/` | 히어로 카드에 두는 예시 이미지 |

이 파일들은 Ghost 페이지가 주소로 불러 씁니다. 옮기거나 이름을 바꾸려면 Ghost Home 페이지도 함께 고치세요.
'처음이라면 이 다섯 편부터'는 처음 온 독자에게 권하는 지난 호 다섯 편을 고정해 둔 목록입니다. 새 호가 나와도 바뀌지 않습니다. 각 줄의 숫자와 그 설명은 그 글의 Ghost 발췌문 첫머리에서, 제목과 자료 이름은 Ghost 제목(콜론 앞뒤)에서 가져왔으니, Ghost에서 제목이나 발췌문을 고치면 여기도 같이 고칩니다. 다섯 편을 바꿀 때는 `home.html`의 `.wd-picks` 목록을 고칩니다.

히어로 카드는 특정 호에 묶이지 않은 예시 한 장입니다(`hero/entry-level-dev-postings.png`, 미국 개발자 채용 공고 가운데 신입 자리 4.5%). 매주 바꿀 필요가 없고, 바꾸고 싶을 때 `hero/`에 새 이미지(카드 바탕색 #262626 위에 가로 384px 기준으로 그려 3배인 1152px로 내보냄)를 넣고 `home.html`의 `data-src`, `width`·`height`, `alt`를 고칩니다. 손글씨 줄의 글자를 바꾸면 `home.css` 맨 위 글꼴 주소의 `text=`에도 그 글자를 넣습니다.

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
