"""Small, editable specifications extracted from listed elevation descriptions.
These are facts about sites, not building-name style choices. 'G' and 'U'
denote ground and upper construction, 'n' is the number of upper window
axes and 'floors' excludes the mansard. Nothing in a record asserts a
recent paint colour or an unchanged house interior.
"""
from dataclasses import dataclass,replace
from typing import Optional
import re
NHLE='https://historicengland.org.uk/listing/the-list/list-entry/'
@dataclass(frozen=True)
class Front:
    series:str
    floors:int
    n:int
    G:str='stock'
    U:str='stock'
    door:str='fan'
    ground:str='square'
    sash:str='bar'
    first:str='flat'
    head:str='flat'
    order:str=''
    roof:str=''
    rail:str=''
    balcony:str=''
    crown:str='stone'
    gn:int=0
    side:int=-1
    rank:int=0
    trim:str=''
    feature:str=''
    chimneys:bool=False
    recessed:bool=False
    def alter(self,**kw):return replace(self,**kw)
def design(code,no):
    # Selection always requires the site's list id and, where applicable,
    # a matching side of the street. Number suffixes refer to the same axis.
    found=re.match(r'^(\d{1,4})',str(no))
    if not found:return
    h=int(found.group())
    if code==1066858 and 87<=h<=101 and h%2:
        return Front('Eaton Terrace',3 if h>=97 else 4,2,'channel','render' if h==95 else 'stock',
                    'fan','arch',roof='mansard' if h==89 or h>=97 else '',balcony='bar' if h in (99,101) else 'anthemion',rail='spear')
    if code==1356961 and h in (3,4):
        return Front('Derby Street',4,2,'render','brown','consoleFan',sash='plain',head='red',
                  balcony='iron' if h==4 else '',rail='torch')
    if code==1186054 and h in (118,120):
        return Front('Kennington pair',3,3 if h==118 else 2,'render','render',
                 'openHood' if h==118 else 'bracket','bay' if h==118 else 'square','bar',
                 'mould','mould',roof='gambrel',crown='modillion',gn=2,side=1,
                 feature='blocked' if h==118 else 'oriel')
    if code==1358266 and h%2 and 233<=h<=291:
        focus=h in (233,259,261,263,265,291)
        return Front('Kennington Road',3,3,'arcade' if focus else 'stock','stock',
                 'fan','arch' if focus else 'square',roof='mansard',trim='impost' if focus else '',
                 crown='brickdentil' if h in (261,263,265) else 'stone')
    if code in (1066488,1066340) and h%2:
        a=code==1066488
        raised=h in ({3,11,17,19,25,33} if a else {17,25,33,39})
        return Front('Alderney Street' if a else 'Cambridge Street',3,2,'channel','stock','square',
                     'square','margin','hood' if a else 'mould','mould',balcony='iron',rank=int(raised),
                     crown='modillion' if a else 'dentil',rail='spear',trim='quoin' if raised and not a else '')
    if code in (1066851,1066852):
        r=code==1066851
        focus=h in ({103,104,109,110,111,112,117,118} if r else {8,9,14,15,16,22,23})
        pair=str(no)=='107-108' and r
        return Front('Eaton Square',4,6 if pair else 3,'channel','render' if not r or focus else 'stock','doric',
                   'arch','margin','hood','mould','column' if focus and r else 'giant' if focus else '',
                   'mansard','spear','stone' if focus and r else 'iron','dentil',rank=int(focus),trim='attic',feature='pair' if pair else '')
    if code==1358211:
        return Front('Cardigan Street',2,2,'stock','stock','trellisPair','arch','bar','flat',rail='low',gn=3,
                  side=0,trim='greekKey',crown='dentil',rank=((h-1)//4)%2)
    if code==1080447 and not h%2:
        return Front('Courtenay Street',2,2,'stock','stock','lozenge' if h<=60 or h>=78 else 'trellis',
                   'arch','bar','flat',rail='low',trim='greekKey',crown='dentil')
    if code==1061394:
        return Front('Bourdon Street',2,3,'red','red','carriage','coach','bar','arch','arch',
                     roof='gabled',side=0,trim='sandstone',crown='brickdentil',feature='stable')
    if code==1219297:
        raised=h in (65,70,71,76)
        return Front('Chester Square',4,1 if raised else 2,'channel','render','square','square','plain',
                  'segment' if raised else 'mould','mould','giant' if raised else '','mansard',
                  'spear','anthemion','cornice',gn=2,rank=int(raised),trim='attic')
    if code in (1292018,1292022):
        focus=h in ({25,30,31,36} if code==1292018 else {38,43,48})
        return Front('Belgrave Square',4,4 if h==31 else 5 if h==43 else 3,'channel','render','leafPorch','arch','plain',
                  'pediment' if focus else 'mould','mould','column' if focus else '',
                  'lowMansard','spear','iron','dentil',rank=int(focus),trim='balustrade')
    if code==1263532 and (h==3 or h%2 and 7<=h<=25):
        return Front('Montford Place',3,2,'stock','stock','ogee' if h==3 else 'three' if h==19 else 'seven' if h==25 else 'fan',
                  'arch','bar',rail='spear' if h==25 else '',gn=3,feature='casements' if h==11 else 'shortSix' if 13<=h<=23 else 'eight',
                  chimneys=True,roof='slate')
    if code==1080387 and h%2==0:
        c=h in (148,150,152)
        return Front('Kennington Park Road',4 if c else 3,3,'stock','stock','reeded','square','bar',
                  balcony='iron' if c else '',trim='hood')
    if code==1265008 and h%2:
        f=h in (29,37,39,41,49)
        return Front('St George’s Drive',4,3 if f else 2,'channel','render','ionic',
                  'square','plain','segment','hood','giant' if f else '',balcony='stone',crown='modillion',
                  trim='quoin' if f else '',feature='atticArch' if f else '',rank=int(f))
    if code==1385855 and h%2:
        return Front('St George’s Road',3,2,'channel' if h in (81,83)else 'brown','brown','fan',
                  'square','bar',gn=3,trim='pilaster' if h==81 else '')
    if code==1080480:
        return Front('Cleaver Square',3,1,'channel','stock','bracket','square','margin','pediment',
                 'mould',gn=2,trim='quoin' if h in (26,33) else 'pilaster',crown='cornice')
    if code==1211247 and h%2:
        c=h in (117,123,125,127,133)
        return Front('Ebury Street',4,2,'render','stock','square',
                     first='arch' if c else 'flat',roof='mansard' if h in (121,123) else '',
                     rail='spear',balcony='iron',trim='attic',crown='cornice',rank=int(c))
    if code==1064955 and h%2:
        c=105<=h<=113
        return Front('Stamford Street',4,2,'channel' if c else 'stock','stock','square',
                  'square','bar','mould','mould',trim='quoin' if h in (95,97,121,123) else '',crown='cornice')
