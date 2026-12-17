import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
"""Human-reviewed references for the offline business map. The map remains
local until an explicit click opens a well-known host in the default browser.
No phone numbers, ratings or hard-coded opening hours.
"""
from doorframe import profiles
from core import *
from scout import geo
from urllib.parse import quote,urlparse

LINKS=[
  "https://www.tesco.com/store-locator/london/tesco-99d46844-eb70-4634-9d37-e6d74f05b2ba",
  "https://www.pret.co.uk/en-GB/shop-finder",
  "https://www.lolas.co.uk/pages/store-location/westminster-underground-station",
  "https://www.allinlondon.co.uk/directory/cafes-tea-rooms/25025-caffe-nero",
  "https://www.treatsfoods.co.uk/our-stores.html",
  "https://www.londononline.co.uk/profiles/117079/",
  "https://www.southbankcentre.co.uk/food-and-drink/giraffe/",
  "https://www.southbankcentre.co.uk/food-and-drink/la-gamba/",
  "https://www.southbankcentre.co.uk/food-and-drink/pret-a-manger/",
  "https://www.foyles.co.uk/shops/london-royal-festival-hall",
  "https://www.southbankcentre.co.uk/food-and-drink/strada/",
  "https://www.southbankcentre.co.uk/food-and-drink/wagamama/",
  "",
  "",
  "https://historicengland.org.uk/listing/the-list/list-entry/1462592",
  "https://www.allinlondon.co.uk/directory/cafes-tea-rooms/226036-zen-cafe-bakery",
  "https://www.redlionwestminster.co.uk/find-us",
  "https://www.ststephenstavern.co.uk/find-us",
  "https://www.shop.parliament.uk/pages/shop-opening-hours",
  ""
]
BRIDGE='Westminster Station · Bridge Street'
HALL='Southbank Centre · SE1 8XX'
RECORDS=[
 ('8–9 Bridge Street · SW1A 2JR','威斯敏斯特站拱廊里的小型超市。','门店官网'),
 (BRIDGE,'车站附近的三明治和咖啡店。','品牌门店查询'),
 ('Westminster Station · SW1A 2JR','车站内的纸杯蛋糕和甜品柜台。','门店官网'),
 ('Bridge Street · Westminster','西侧拱廊下的意式咖啡店。','商户目录'),
 ('6 Bridge Street · Westminster','供应三明治和简餐的沿街小店。','门店官网'),
 (BRIDGE,'报刊和旅行小物。现时经营者尚未核实。','商户目录'),
 (HALL,'皇家节日音乐厅河侧的家庭餐厅。','场馆资料'),
 (HALL,'河边露台上的西班牙小食餐厅。','场馆资料'),
 (HALL,'面向泰晤士河的三明治与咖啡店。','场馆资料'),
 ('Royal Festival Hall · SE1 8XX','靠近河边步道的书店。','门店官网'),
 (HALL,'露台边的意式餐厅。','场馆资料'),
 (HALL,'南岸中心河侧的亚洲风味餐厅。','场馆资料'),
 ('The Queen’s Walk · South Bank','步道北端的纪念品铺。当前店名待核。','位置参考'),
 ('County Hall · The Queen’s Walk','水族馆对面的冰淇淋亭。经营者待核。','位置参考'),
 ('Northumberland Avenue · WC2N 5AQ','伦敦绿色车夫茶亭。现实出入按现场规定。','历史名录'),
 ('County Hall · SE1 7PB','郡政厅旁的咖啡烘焙铺，营业状态待核。','商户目录'),
 ('48 Parliament Street · SW1A 2NH','议会街街角的英式酒吧，主营馅饼与啤酒。','门店官网'),
 ('10 Bridge Street · SW1A 2JR','威斯敏斯特站附近的历史酒吧。','门店官网'),
 ('12 Bridge Street · SW1A 2JX','面向公众的议会书籍和纪念品商店。','门店官网'),
 ('Derby Gate · Westminster','临街门厅。游戏中仅开放前厅，无商家资料。','位置参考')
]

def card(e):
    i=e.i;address,short,level=RECORDS[i]
    pos=geo(e.h.p)
    coords=','.join(f'{v:.7f}'for v in pos)
    key='威斯敏斯特站' if i<6 else '皇家节日音乐厅'if i<12 else '维多利亚堤岸'if i==14 else '女王步道'if i in(12,13,15) else '议会街与桥街'
    if i in (5,12,13,15,19):q=coords
    else:
        name={1:'Pret A Manger Westminster Station',2:"Lola’s Cupcakes Westminster",3:'Caffè Nero Westminster Station',4:'Treats',8:'Pret A Manger Royal Festival Hall',14:"Cabmen’s Shelter Northumberland Avenue",18:'Houses of Parliament Shop'}.get(i,e.s.name)
        q=name+' '+address.split(' · ')[0]+' London UK'
    url='https://www.google.com/maps/search/?api=1&query='+quote(q)
    return dict(area=key,address=address,description=short,website=LINKS[i],mapURL=url,verified=level)

def add_directory(entries):
    rows=[dict(a,**card(e))for a,e in zip(entries,profiles(),strict=True)]
    assert len(rows)==20
    assert all(r['id']==j and r['mapURL'].startswith('https://www.google.com/maps/search/?api=1&query=')for j,r in enumerate(rows))
    lines=['# 绿色区街铺和门厅','', '更新于 2026 年 12 月 17 日。编号与游戏地图一致。地址用于辨认地点，游戏内门洞依照模型调整。空间、货品和可进入范围属于场景设计。现场营业和出入以各机构为准。', '',
        '|编号|地点|位置|外部资料|地图|','|---|---|---|---|---|']
    for r in rows:
        source='['+r['verified']+']('+r['website']+')' if r['website'] else '未核对经营者'
        lines.append('|{:02d}|{}|{}|{}|[查看位置]({})|'.format(r['id']+1,r['name'],r['address'],source,r['mapURL']))
    lines+=['','地图底图来自本地矢量街道资料 © OpenStreetMap contributors 和 Environment Agency。店名和网页为识别与查询用途，不代表品牌合作。没有下载在线地图图块或街景照片。只有手动点击网页按钮才会在外部浏览器打开相应位置。']
    (ROOT/'reports/Green/地点与来源.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    return rows
if __name__=='__main__':
    f=LAYER/'Portals.json';data=read(f)
    data['premises']=add_directory(data['premises'])
    pk.write(f,data)
    print('places',len(data['premises']),'links',sum(map(bool,LINKS)))
