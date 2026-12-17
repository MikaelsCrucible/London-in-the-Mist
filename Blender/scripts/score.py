"""After Rain · a chamber miniature. All times in seconds, pitches at concert A=440.
The cue expands and contracts with the 12 shots. No melodic loops or song recordings.
Run with tools/py/python -X utf8 scripts/score.py after notecheck.py.
"""
from pathlib import Path
import sys,json,math,csv
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from soundlib import *
from notecheck import midi
def compose():
 tuning=json.loads((ROOT/'logs/tuning.json').read_text(encoding='utf8'))
 folder=ROOT/'source/notes'
 orchestra=blank();keybed=blank();mallets=blank()
 rng=np.random.default_rng(1872)
 logbook=[]
 layouts={'piano':(.035,.741,42,4670),'harp':(-.269,.75,141,5710),'chime':(.251,.75,392,7400),
   'cello':(.192,.732,63,3480),'bass':(.054,.49,31,813),'viola':(-.157,.727,100,4310),'violin':(-.326,.68,159,5810)}
 @functools.lru_cache(maxsize=20)
 def read(path):
  fs,y=unpack(folder/path)
  # A few high notes have a hard left/right null in mono from microphone spacing.
  # Reset polarity per recording before shifting so the attack survives a phone speaker.
  if path.startswith(('piano','harp')) and np.corrcoef(y[:3*fs].T)[0,1]<-.35:y[:,1]*=-1
  return fs,y
 def event(inst,note,t,dur,gain,attack=None,release=None,panDelta=0.,bend=0.):
  m=midi(note)
  struck=inst in ('piano','harp','chime')
  field,xwidth,low,high=layouts[inst]
  options=[r for r in tuning if r['voice']==inst or inst=='piano' and r['voice']=='piano2']
  def cost(r):
   dist=abs(m-r['estimate'])
   early=2*max(0,min(.95,dur*.6)-r['end']*.91)
   return dist+early+rng.random()*.475
  row=min(options,key=cost)
  semis=m-row['estimate']-.00974*row['cents']+bend*.01+rng.uniform(-.012,.012)
  file=row['file'];fs,y=read(file)
  rat=2**(semis/12.)
  block=0 if struck else min(int(fs*max(0.,row['start']-.04)),len(y)//7)
  want=round(fs*rat*(dur+.14))
  y=speed(y[block:block+want],rat,fs)[:n(dur)].copy()
  high*=rng.uniform(.89,1.055)
  y=eq(y,low,high,3 if inst in ('piano','cello') else 2)
  if struck:
   y=to(y,gain,q=98,window=.069)
   a=attack if attack is not None else (.013 if inst=='chime' else .0035)
   r=release if release is not None else min(.943,dur*.37)
   fade(y,a,r)
   decay=np.exp(-np.arange(len(y),dtype='f')/(RATE*(3.5 if inst=='piano' else 2.6)))
   y*=decay[:,None]
   if inst=='piano':field+=min(.31,max(-.27,(m-59)*.0104))
  else:
   y=to(y,gain,q=89,window=.21)
   a=attack if attack is not None else min(1.5,dur*rng.uniform(.242,.416))
   r=release if release is not None else min(1.471,dur*.319)
   f=env(y,[(0,.712),(.25*dur,.857),(.43*dur,1.0),(.789*dur,.78),(.943*dur,.931),(dur,.771)])
   y*=f[:,None]
   fade(y,a,r,1.44)
  field+=panDelta+rng.uniform(-.034,.034)
  place=pan(y,field,xwidth)
  lay(keybed if inst=='piano' else mallets if struck else orchestra,place,t)
  logbook.append([round(t,4),round(len(place)/RATE,4),inst,note,m,round(gain,2),round(field,3),file,round(semis,4)])
 def line(inst,data):
  for t,p,d,g in data:
   if not p:continue
   for j,k in enumerate(p.split()):
    event(inst,k,t+j*rng.uniform(.017,.054),d,g-(1.62 if j else 0))
 # Entry and withdrawal of low strings. Contact with the river makes the bass closest.
 line('bass',[(3.21,'D2',4.84,-39.2),(7.937,'B1',4.36,-39.84),
    (11.0,'G1',6.37,-37.5),(16.29,'E2',4.94,-40.44),(20.11,'A1',4.117,-38.73),
    (22.71,'B1',6.42,-33.6),(27.928,'G1',6.86,-35.3),(32.7,'D2',5.72,-34.32),
    (37.37,'F#1',4.973,-36.4),(41.96,'G1',5.97,-34.45),(46.75,'E2',5.34,-35.57),
    (50.416,'A1',3.851,-36.93),(52.43,'B1',4.73,-35.91),(55.901,'G1',5.079,-36.45),
    (59.486,'D2',6.91,-34.83),(64.776,'D2',5.273,-39.67)])
 line('cello',[(.068,'D3',6.624,-36.74),(3.37,'A2',4.172,-39.69),
    (5.021,'B2',6.726,-34.36),(9.66,'D3',3.714,-37.03),(10.493,'G2',6.842,-34.02),
    (15.974,'E3',5.125,-34.76),(19.429,'A2',4.03,-36.21),(22.017,'B2',7.217,-35.13),
    (23.514,'F#3',5.826,-36.77),(28.17,'G2',5.913,-33.37),(28.932,'B3',3.052,-35.646),
    (31.294,'A3',3.52,-33.19),(33.861,'F#3',4.812,-32.71),(37.439,'D3',4.513,-35.69),
    (40.494,'A2',3.196,-37.31),(42.037,'G2',6.706,-34.54),(43.184,'D3',4.629,-38.22),
    (46.924,'E3',4.426,-34.76),(49.84,'A2',4.13,-37.17),(52.155,'B2',5.08,-33.96),
    (55.752,'G2',5.186,-34.39),(59.04,'A2',3.31,-35.47),(60.58,'D3',6.25,-32.533),
    (64.448,'A2',4.926,-38.12)])
 line('viola',[(2.754,'F#3',5.64,-39.98),(5.487,'D4',3.842,-38.88),(8.077,'C#4',3.812,-40.65),
    (10.22,'B3',6.814,-36.57),(14.68,'D4',2.832,-40.64),(16.3,'G3',5.089,-39.4),
    (19.246,'E4',4.749,-39.3),(21.943,'D4',7.629,-37.402),(26.257,'C#4',3.444,-39.42),
    (28.02,'B3',6.36,-34.98),(30.4,'D4',4.416,-37.43),(32.98,'E4',3.41,-34.71),
    (35.158,'F#4',3.882,-36.41),(37.771,'A3',5.993,-36.41),(41.974,'B3',6.884,-35.778),
    (46.588,'G3',5.43,-37.342),(50.028,'C#4',3.55,-38.492),(52.152,'D4',4.73,-37.952),
    (55.735,'B3',5.387,-35.618),(59.404,'A3',6.19,-35.11),(62.537,'F#4',4.618,-38.26),
    (64.649,'E4',4.212,-40.17)])
 # Thin upper register, no sustained violin until the view is across the river.
 line('violin',[(8.237,'F#4',4.81,-44.34),(10.623,'A4',6.513,-44.94),(15.92,'G4',4.489,-43.34),
    (18.79,'F#4',3.231,-42.51),(21.34,'E4',3.157,-42.61),(23.01,'F#4',5.774,-42.611),
    (26.167,'A4',4.133,-41.764),(28.643,'B4',4.529,-38.7),(31.513,'A4',6.56,-37.64),
    (33.7,'D5',3.896,-43.403),(36.504,'C#5',2.646,-41.82),(38.06,'F#4',4.964,-43.34),
    (41.535,'G4',5.317,-39.54),(44.716,'A4',3.486,-42.117),(46.671,'B4',5.329,-39.39),
    (50.154,'A4',3.209,-40.69),(52.003,'F#4',5.823,-41.43),(55.588,'E4',4.184,-40.75),
    (58.127,'F#4',6.901,-38.15),(59.449,'A4',6.653,-39.399),(64.283,'D4',5.22,-40.64)])
 # Two voices on one upright. The coda returns to the opening unaccompanied.
 line('piano',[
 (.537,'D3 A3',5.48,-34.13),(1.527,'A4',4.731,-29.25),(3.135,'E4',3.216,-30.71),
 (4.065,'F#4',3.594,-28.62),(5.469,'C#5',2.446,-33.727),(6.093,'B4',3.055,-29.719),
 (6.388,'D3 F#3',4.941,-35.02),(7.989,'A4',2.684,-32.932),(9.16,'D4',3.57,-32.419),
 (10.918,'G2 D3',5.146,-33.14),(11.764,'B3',4.122,-30.84),(12.571,'F#4',2.778,-32.69),
 (14.074,'A4',2.847,-29.852),(15.794,'D4',2.954,-33.128),(16.989,'E3 B3',4.474,-33.099),
 (17.935,'G4',2.157,-30.476),(19.551,'F#4',2.912,-30.742),(20.434,'E4',3.014,-33.959),
 (21.951,'C#4',2.518,-32.746),(23.061,'B2 F#3',4.892,-33.904),(24.079,'D4',3.43,-34.315),
 (25.687,'F#4',2.98,-32.181),(27.241,'C#4',2.898,-33.01),(28.983,'G3 D4',4.928,-30.579),
 (29.636,'B4',3.819,-28.788),(31.117,'D5',2.214,-31.93),(31.928,'A4',3.524,-29.407),
 (33.401,'F#4 D4',4.141,-32.31),(34.227,'E5',2.182,-33.703),(35.124,'D5',2.691,-30.89),
 (36.641,'C#5',2.11,-32.81),(37.594,'A4',3.187,-32.472),(38.328,'F#3 C#4',3.84,-32.269),
 (40.678,'E4',3.03,-32.839),(42.169,'A3',3.294,-31.581),(43.056,'B3 D4',3.26,-31.792),
 (45.246,'F#4',2.788,-31.674),(46.164,'A4',3.296,-31.014),(48.036,'E3 B3',3.976,-33.56),
 (49.148,'D5',3.102,-30.981),(50.353,'C#5',2.321,-31.882),(51.242,'A4',2.572,-29.809),
 (52.915,'B2 F#3',3.849,-32.318),(53.806,'D4',3.24,-32.217),(55.496,'C#4',2.487,-34.11),
 (56.723,'G2 D3',4.137,-32.261),(57.072,'B3',3.881,-31.755),(58.703,'A4',3.083,-31.117),
 (59.877,'D3 A3',5.341,-32.742),(60.693,'E4',2.934,-29.927),(61.594,'F#4',4.052,-29.42),
 (63.233,'C#5',2.786,-33.32),(63.964,'D5',2.611,-31.601),(65.949,'A4',4.443,-31.547),
 (66.614,'D3 A3',4.769,-34.813),(67.637,'E4',3.979,-33.126),(68.678,'F#4',3.255,-33.887)])
 line('harp',[
 (5.144,'A3',2.45,-37.494),(5.427,'D4',2.56,-37.922),(5.753,'F#4',2.37,-37.556),
 (9.881,'F#3',2.79,-38.3),(10.286,'A3',2.59,-37.016),(10.713,'D4',2.91,-34.73),
 (13.099,'G3',2.28,-38.733),(15.249,'B3',2.23,-37.981),(19.102,'D4',2.415,-36.583),
 (22.712,'A3',2.689,-39.26),(27.707,'B3',2.562,-36.71),(28.005,'D4',2.151,-36.12),
 (28.326,'F#4',2.12,-37.94),(28.618,'A4',2.414,-35.87),(30.316,'G3',2.385,-37.183),
 (32.718,'D4',2.73,-37.24),(33.008,'F#4',2.521,-38.761),(34.89,'A3',2.262,-35.918),
 (36.204,'D4',1.81,-36.147),(38.979,'F#3',2.464,-37.481),(40.338,'A3',2.873,-39.065),
 (42.086,'D4',2.86,-35.754),(42.495,'A3',2.57,-35.993),
 (47.921,'G3',2.96,-36.657),(48.392,'B3',2.583,-37.22),(48.779,'D4',2.625,-36.158),
 (49.631,'E4',2.718,-35.235),(50.653,'A3',2.167,-36.611),(51.74,'E4',2.216,-36.367),
 (54.388,'B3',2.357,-36.799),(55.821,'A3',2.38,-38.576),(56.311,'D4',2.662,-37.713),
 (58.049,'E4',2.312,-36.278),(59.275,'D4',2.282,-37.448),(60.025,'A4',2.639,-38.133),
 (63.494,'D4',2.95,-37.743),(64.947,'A3',3.662,-38.193)])
 for j,(pitch,vol) in enumerate(zip('G3 D4 B3 D4 G3 A3 D4 B3 G3 D4 B3 D4'.split(),[-32.134,-37.2,-35.1,-38.7,-34.8,-37.25,-35.12,-36.33,-33.78,-37.48,-36.039,-38.77])):
  event('harp',pitch,42.994+j*.416667+rng.uniform(-.019,.019),1.391,vol)
 for t,note,v in [(6.175,'B5',-45),(29.071,'D5',-45.341),(33.673,'A5',-44.316),
   (35.214,'D6',-46.05),(37.81,'A5',-48.2),(47.927,'B5',-44.86),(60.074,'D6',-44.992),(64.161,'D6',-46.316)]:
  event('chime',note,t,3.79,v-6.57,.051,1.14)
 # The early reflections and the diffuse tail are shared across sections, with separate sends.
 dry=eq(keybed+.947*mallets,37,6970)
 keys=eq(dry+pan(room(dry,rt=3.614,delay=.0291,seed=103,brightness=4910,late=.647),0,.91),32,7810)
 bowed=eq(orchestra+pan(room(orchestra,rt=3.244,delay=.0216,seed=717,brightness=4620,late=.602),0,.842),34,6830)
 # Give the cabin, the arch, the pavement and the passing train space in the mix.
 keys*=env(keys,[(0,1.138),(9,1.087),(16,1.183),(20,1.134),(23.2,.626),(26.42,.55),(29,1.118),(33.55,1.175),(37.87,1.123),(40.22,.792),(43,1.084),(47,1.127),(52,1.028),(56.3,.753),(60,1.013),(66,1.053),(70,1.134)])[:,None]
 bowed*=env(bowed,[(0,.432),(3.2,.463),(5.87,.748),(8.54,.65),(11.2,.792),(14.9,.715),(18.2,.577),(21.3,.616),(23.5,.35),(25.72,.265),(27,.479),(29.67,.833),(33.77,.958),(35.56,.946),(37.41,.704),(38.45,.363),(40.56,.238),(43.33,.671),(46.67,.689),(49.43,.851),(52,.76),(55.44,.516),(57.3,.492),(59.69,.857),(62.63,.961),(65.96,.731),(67.41,.506),(70.09,.19)])[:,None]
 fade(keys,.18,2.432);fade(bowed,.869,2.295)
 chan('keys',keys);chan('strings',bowed)
 with (MEDIA/'notes.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['onset_s','duration_s','voice','pitch','midi','level_dB','pan','sample','transpose_st']);w.writerows(sorted(logbook))
 print('Write',len(logbook),'notes',len(set(r[7] for r in logbook)),'source WAVs',flush=True)
 preview=keys+bowed
 log(preview,'chamber')
 save(WORK/'chamber.wav',preview,gain=min(4,-1-level(abs(preview).max())))
 print('LV',loudness(WORK/'chamber.wav'))
 print('RMS',report(preview),flush=True)
if __name__=='__main__':compose()
