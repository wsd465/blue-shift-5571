"""BLUE SHIFT / BB-0417 v1.0. Python 3.11+, standard library only."""
import concurrent.futures as cf
import hashlib,json,os,re,shutil,sys,time,urllib.request,zipfile
from pathlib import Path
here=Path(__file__).resolve().parent
url='https://github.com/wsd465/blue-shift-5571/releases/download/v1.0/'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def ok(p,v):return p.is_file() and p.stat().st_size==v['bytes'] and sha(p)==v['sha256']
def require(test,msg):
    if not test:raise ValueError(msg)
def check(root):
    root=root.resolve()
    sums=root/'SHA256SUMS.txt'
    require(sha(sums)=='07a8ae76c3258cb367c7968f4dd396f5ad5d04fa3fddb924c10f50e8c86b4ae5','Incorrect file index')
    rows=sums.read_text('utf-8-sig').splitlines()
    for line in rows:
        hh,rel=line.split('  ',1);p=(root/rel).resolve()
        require(p.is_relative_to(root) and p.is_file() and sha(p)==hh,rel)
    for j in range(1,7):
        folder=root/'04_render'/f'SH0{j}0'
        require(sorted(p.name for p in folder.glob('*.png'))==[f'{k:04d}.png' for k in range(1,241)],str(folder))
    print('SHA256 OK',len(rows),'files + SHA256SUMS.txt / 6 shots / 1440 frames',flush=True)
def restore(out,local=None):
    out=out.resolve();root=out/'BB-0417';cache=out/'downloads'
    cache.mkdir(exist_ok=True,parents=True)
    require(sha(here/'parts.json')=='782c8392b7c8d88cafaa357ddad02bdb49cbfddcb6513baa564018cfa434c662','Incorrect parts.json')
    index=json.loads((here/'parts.json').read_text('utf8'))
    def fetch(v):
        name=v['name'];p=(local or cache)/name
        if ok(p,v):return p
        if local:raise ValueError('Missing or damaged part: '+name)
        tmp=p.with_suffix(p.suffix+'.partial')
        for attempt in range(8):
            try:
                with urllib.request.urlopen(url+name,timeout=180) as src,tmp.open('wb') as dst:
                    shutil.copyfileobj(src,dst,1024*1024)
                require(ok(tmp,v),'Checksum error: '+name)
                os.replace(tmp,p);return p
            except Exception:
                if attempt==7:raise
                time.sleep(5*(attempt+1))
    seen=set()
    for v in index:
        name=v['name'];z=cache/name
        require(re.fullmatch(r'BlueShift_(Main|SH0[1-6]0)\.zip',name),name)
        print('Preparing',name,len(v['parts']),'parts',flush=True)
        if not ok(z,v):
            with cf.ThreadPoolExecutor(6) as pool:pieces=list(pool.map(fetch,v['parts']))
            temp=z.with_suffix('.joining')
            with temp.open('wb') as dst:
                for p in pieces:
                    with p.open('rb') as src:shutil.copyfileobj(src,dst,1024*1024)
            require(ok(temp,v),name);os.replace(temp,z)
        print('ZIP SHA256 OK',name,flush=True)
        with zipfile.ZipFile(z) as archive:
            for info in archive.infolist():
                target=(out/info.filename).resolve()
                require(target.is_relative_to(root) and target not in seen and not info.is_dir(),info.filename)
                seen.add(target);target.parent.mkdir(parents=True,exist_ok=True)
                if target.exists():
                    with archive.open(info) as src:
                        if sha(target)!=hashlib.file_digest(src,'sha256').hexdigest():raise FileExistsError('Use a new destination: '+str(target))
                    continue
                tmp=target.with_suffix(target.suffix+'.restoring')
                with archive.open(info) as src,tmp.open('wb') as dst:shutil.copyfileobj(src,dst,1024*1024)
                os.replace(tmp,target)
        z.unlink()
    require(len(seen)==1517,'Incorrect file count')
    check(root)
if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--check':check(Path(sys.argv[2]))
    elif len(sys.argv)==2:restore(Path(sys.argv[1]))
    elif len(sys.argv)==4 and sys.argv[2]=='--parts-dir':restore(Path(sys.argv[1]),Path(sys.argv[3]).resolve())
    else:raise SystemExit('python restore.py ./restored [--parts-dir ./parts]  OR  python restore.py --check ./restored/BB-0417')

