"""Name-and-address audit. Food Standards Agency public listings, OGL 3.0.
Hold no ratings, logos, contact details or private addresses. The catalogue
is evidence of a trading name at an address, not of a particular door.
"""
import sys,re,collections,hashlib,datetime,time,html
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from reference_index import *
import xml.etree.ElementTree as xml
URL='https://ratings.food.gov.uk'
REGIONS=('Westminster','Lambeth','Southwark','Camden','City of London Corporation','Kensington and Chelsea','Islington','Wandsworth')
def get():
    index=D/'FHRSindex.html'
    if not index.exists():
        q=session.get(URL+'/open-data',timeout=30);q.raise_for_status()
        index.write_bytes(q.content)
    lookup={name:URL+link for link,name in re.findall(r'<a href="(/api/open-data-files/[^"]+\.xml)">([^<>]+?) \(English language\)',index.read_text('utf-8'))}
    directory=D/'traders';directory.mkdir(exist_ok=True)
    allrows=[];audit={}
    for borough in REGIONS:
        if borough not in lookup:print(borough,'missing');continue
        url=lookup[borough];dest=directory/(Path(url).stem+'.json')
        if dest.is_file():
            cache=load(dest);allrows+=cache['data'];audit[borough]=cache['header']
            continue
        try:
            time.sleep(1.3)
            q=session.get(url,timeout=(10,67));q.raise_for_status()
            f=xml.fromstring(q.content)
        except Exception as e:print(borough,str(e)[:165],flush=True);continue
        results=collections.Counter()
        data=[]
        for node in f.iter('EstablishmentDetail'):
            read=lambda one:(node.findtext(one)or '').strip()
            kind=read('BusinessType');cat=read('BusinessTypeID')
            if cat not in ('1','7844','7843','7840','7841','7847','7845','4613') and not re.match('Restaurant|Pub|Retailer|Takeaway|Hotel',kind):continue
            if not re.match('Restaurant|Pub|Retailer|Takeaway|Hotel|Other catering premises|Retailers',kind,re.I):continue
            if read('PostCode')==''or read('BusinessName')=='':continue
            try:e,n=en(float(read('Geocode/Longitude')),float(read('Geocode/Latitude')))
            except Exception:continue
            if not(-2230<e<2230 and -2230<n<1680):continue
            if kind.startswith(('Other','Hotel')):continue
            results[kind]+=1
            name=html.unescape(read('BusinessName'))
            addresses=[read('AddressLine'+str(i))for i in range(1,5)]
            rid=read('FHRSID')
            data.append(dict(key=rid,name=name,address=[x for x in addresses if x],postcode=read('PostCode'),
                             category=kind,xy=[round(e,2),round(n,2)],borough=borough))
        info={x.tag:x.text for x in f.find('Header')or []}
        info.update(url=url,sha256=hashlib.sha256(q.content).hexdigest(),accessed=str(datetime.datetime.now(datetime.timezone.utc).date()))
        audit[borough]=info
        print(borough,len(data),info,dict(results),flush=True)
        if data:save(dest,dict(header=info,data=data))
        allrows+=data
    save(D/'fsa.json',dict(listings=allrows,source=audit,credit='Food Standards Agency. Contains public sector information licensed under the Open Government Licence v3.0.',terms=URL+'/terms-and-conditions'))
    print('business reference records',len(allrows))
if __name__=='__main__':get()
