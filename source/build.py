import json
from pathlib import Path
from xml.etree import ElementTree
here=Path(__file__).resolve().parent
page=(here/'template.html').read_text(encoding='utf8')
for group in ['trail','review']:
    birds=json.loads((here/(group+'.json')).read_text(encoding='utf8'))
    for bird in birds:
        svg=(here/bird.pop('file')).read_text(encoding='utf8')
        areas={int(el.get('data-i')) for el in ElementTree.fromstring(svg).iter() if 'data-i' in el.attrib}
        assert areas==set(range(len(bird['parts']))),bird['name']
        bird['svg']=svg
    page=page.replace('__'+group.upper()+'__',json.dumps(birds,ensure_ascii=False))
dest=here.parent/'v2'
dest.mkdir(exist_ok=True)
(dest/'index.html').write_text(page,encoding='utf8')
