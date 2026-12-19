# 직업 지도 WEF 2027 편, 2판 (Ghost 기본 서식)

HTML 카드 도구(../card.html) 대신 이미지와 Ghost 기본 카드(콜아웃·토글·버튼)로 쓴 판.

- `build_full.py`: 이미지 HTML을 만든다(`out/`). `node shot.js 2 ...`(캐러셀 c*·대표 이미지 fi), `node shot.js 3 ...`(본문 b*)로 PNG를 뽑는다.
- `build_lexical.py urls.json`: 올린 이미지 주소로 Ghost lexical을 만든다.
- `families.py`: 158개 직업을 직업군 14개로 묶은 표(웬즈데이터가 묶음).
- 서체(Distort, Spoqa Han Sans Neo, 나눔손글씨 펜)와 로고는 라이선스 때문에 저장소에 두지 않는다. 프로젝트 파일에서 `fonts/`로 복사해 쓴다.
- `img/`: c1~c5 인스타·링크드인 캐러셀(1080×1440의 2배), fi 대표·공유 이미지(1200×675의 2배), b1~b3 본문 차트(720폭의 3배).
