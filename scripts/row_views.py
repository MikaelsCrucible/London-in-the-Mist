"""Residential and Swiss Court public checks. An independent ledger of the
stations and which source was used for each new facade."""
from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from on_foot import *
def pick(stage):
    root=R/'build'/stage
    supplied=list(csv.DictReader((root/'residential_fronts.csv').open(encoding='utf-8-sig')))
    cases=[
     ('Eaton Terrace','99'),('Eaton Terrace','95'),('Eaton Terrace','101'),
     ('Kennington pair','118'),('Kennington pair','120'),('Kennington Road','265'),
     ('Kennington Road','233'),('Alderney Street','11'),('Cambridge Street','23'),
     ('Cardigan Street','5-6'),('Courtenay Street','82'),('Bourdon Street','32'),
     ('Eaton Square','103'),('Eaton Square','109'),('Belgrave Square',''),
     ('Montford Place','11'),('St George’s Road','81'),('Ebury Street',''),
     ('Groom Place','24'),('Stamford Street',''),('Derby Street','4'),('Chester Square',''),
     ('Kennington Park Road',''),('Later housing',''),('Interwar or postwar','')]
    rows=[];record=[];dusk=[]
    for case,(street,number) in enumerate(cases):
        options=sorted([r for r in supplied if r['series']==street],key=lambda a:(a['number']!=number,a['number']))
        if not options:continue
        r=options[0]
        i=int(r['wall']);u=float(r['door_m']);l=float(F['L'][i])
        wid=float(np.min(F['clearance'][i]))
        h=float(r['parapet'])+float(r['roof_add'])
        distance=min(wid*.684,17.,max(6.9,h*1.033))
        focus=l*.5
        d=min(4.22,wid*.744)
        sign=1 if u<focus else -1
        for idx,data in enumerate([(focus-l*.081,-distance,focus,-.051,math.degrees(math.atan2(h*.39-1.391,distance)),91.),
              (u+sign*.662,-d,u-.019,-.061,10.36,79.451),
              (l*(-.56 if case%2 else 1.493),-min(distance*.49,5.47),focus,-.006,13.457,87.819)]):
            if case>7 and idx==1:continue
            key=801+len(rows)
            if idx==2 and case in (0,2,3,5,6,11,12,17,18):dusk.append(key)
            if i==68465 and idx==2:data=(l*.88,-3.83,l*.367,-.058,9.911,83.114)
            v=view(i,*data);rows.append(v)
            record.append(dict(plate=key,lens=('broad','entrance','return')[idx],**r))
    save('Rows',[*rows],801,dusk)
    with (root/'house_cameras.csv').open('w',encoding='utf-8-sig',newline='')as f0:
        c=csv.DictWriter(f0,fieldnames=list(record[0]));c.writeheader();c.writerows(record)
    # For the first streets compare the same stations as the old app.
    subset=(B/'NewHouses.csv').read_text('utf8')
    (B/'RowReview.csv').write_text(subset.strip()+'\n'+'\n'.join((B/'Rows.csv').read_text('utf8').splitlines()[1:])+'\n',encoding='utf8')
def court():
    # Survey node in Swiss Court local plane is (9.37,-11.53).
    p0=[
      (22.321,-11.961,9.369,-11.521,14.82,63.28),
      (18.418,-11.496,9.372,-11.521,39.52,34.052),
      (12.017,-18.374,9.372,-11.521,26.371,62.745),
      (-.631,-10.846,9.372,-11.521,18.296,78.391),
      (1.679,-11.829,9.372,-11.521,40.21,38.091),
      (21.371,-10.314,9.372,-11.521,14.717,66.137),
      (15.893,-11.477,9.372,-11.521,28.773,38.821),
      (18.418,-11.496,9.372,-11.521,39.52,34.052),
      (15.893,-11.477,9.372,-11.521,28.773,38.821),
      (6.741,-16.845,9.373,-11.521,31.56,54.191),
      (19.342,-15.084,9.379,-11.531,16.287,72.364)]
    save('Glockenspiel',[view(40432,*args)for args in p0],871,(873,878,879,881))
    ids={771,772,773,774,776,778,780,783,785,786,787,789,791,792,794}
    data=(B/'Glockenspiel.csv').read_text('utf8').splitlines()
    data.extend(row for row in (B/'Switzerland.csv').read_text('utf8').splitlines()[1:]if int(row.split(',')[1])in ids)
    (B/'SwissAgain.csv').write_text('\n'.join(data)+'\n',encoding='utf8')
if __name__=='__main__':
    pick(sys.argv[1]);court()
