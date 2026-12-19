"""WEF 미래 일자리 보고서 2027 편: Ghost 글의 HTML 카드(card.html)를 만든다.
card.src.html(스타일·마크업·스크립트) + wef_roles.json(158개 직업) → card.html
스타일은 모두 .wdmap 아래로 가두고, id는 wdm- 로 시작한다(테마와 부딪히지 않게)."""
import json, pathlib
here = pathlib.Path(__file__).parent
src = (here / 'card.src.html').read_text(encoding='utf-8')
data = json.loads((here / 'wef_roles.json').read_text(encoding='utf-8'))
out = src.replace('__DATA__', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'))
assert '__DATA__' not in out
(here / 'card.html').write_text(out, encoding='utf-8')
print(len(out), 'bytes')
