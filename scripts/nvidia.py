from pathlib import Path
import zipfile,hashlib,json,shutil
R=Path(__file__).resolve().parents[1];z=R/'tools/DLSS45_UE58.zip'
# Official UE 5.8 archive, licensed by the installer. Only Win64 project plugins.
with z.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()=='adeeb59b9635794e05252438bf01307bf8a629769e8f0517237363f690bb380c'
p=R/'Thames/Plugins';p.mkdir(exist_ok=True)
with zipfile.ZipFile(z) as patch:
 for name in patch.namelist():
    if name.endswith('/'):continue
    q=Path(name)
    if ".." in q.parts or q.is_absolute():raise ValueError(name)
    if name.startswith("Plugins/") and q.parts[1] in ['DLSS','StreamlineCore','StreamlineNGXCommon','StreamlineReflex','StreamlineDLSSG']:
        if q.parts[2]=='Intermediate':continue
        if q.suffix=='.pdb':continue
        dest=R/'Thames'/name
    elif name.startswith('Documentation/') or len(q.parts)==1 and q.suffix.lower()=='.pdf':
        dest=R/'tools/NVIDIA'/q.name
    else: continue
    dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.is_file():continue
    with patch.open(name) as a,dest.open('xb') as b:shutil.copyfileobj(a,b)
    if dest.suffix=='.uplugin':print(dest,json.loads(dest.read_text(encoding='utf-8-sig'))['VersionName'])
