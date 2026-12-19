"""Bundle the saved route, rendered plates and survey in one offline Mac preview."""
import base64
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2] / 'build/kensington'
NAMES = {
    'Campus':'南肯辛顿校区', 'Lawn':'Queen’s Lawn', 'Library':'Abdus Salam Library',
    'Entrance':'Imperial 正门', 'Station':'South Kensington 站', 'Thurloe':'Thurloe Street',
    'NaturalHistory':'自然史博物馆', 'Science':'科学博物馆', 'Exhibition':'Exhibition Road',
    'Memorial':'Albert Memorial', 'Gardens':'Kensington Gardens', 'Pond':'Round Pond',
    'Serpentine':'Serpentine Bridge',
}


def main():
    directory=ROOT/'gardens'
    route=json.loads((directory/'route.json').read_text())
    views={v['name']:v for v in route['views']}
    photos=[]
    with tempfile.TemporaryDirectory() as t:
        jpeg=Path(t)/'plate.jpg'
        for key,title in NAMES.items():
            png=directory/(key+'.png')
            if not png.exists():
                png=ROOT/'walk'/png.name
            subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','88',str(png),
                            '--out',str(jpeg)],check=True,stdout=subprocess.DEVNULL)
            image=base64.b64encode(jpeg.read_bytes()).decode()
            photos.append(dict(**views[key],title=title,src='data:image/jpeg;base64,'+image))
    route['views']=photos
    html=(directory/'SouthKen.html').read_text('utf-8')
    extra=Path(__file__).with_name('gallery.html').read_text('utf-8')
    extra=extra.replace('__TOUR__',json.dumps(route,ensure_ascii=False,separators=(',',':')))
    (ROOT/'Explore.html').write_text(html.replace('</html>',extra+'\n</html>'),'utf-8')


if __name__ == '__main__':
    main()
