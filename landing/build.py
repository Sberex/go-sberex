"""Build self-contained static files using Python 3, without installing dependencies."""
from pathlib import Path
import argparse, hashlib, shutil, subprocess
p=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--preview',action='store_true',help='Block search indexing; omit the custom domain.')
args.add_argument('--output',type=Path,default=p/'dist')
a=args.parse_args()
subprocess.run(['python3',str(p/'render.py')],check=True)
out=a.output.resolve()
if out==p or p not in out.parents:
    raise SystemExit('Output must be a subdirectory of landing/.')
if out.exists(): shutil.rmtree(out)
out.mkdir(parents=True)
for f in ['index.html','styles.css','main.js','favicon.ico','apple-touch-icon.png','robots.txt','sitemap.xml']:
    shutil.copy2(p/f,out/f)
shutil.copytree(p/'assets',out/'assets')
index=(out/'index.html').read_text()
css=(out/'styles.css').read_text()
for font in ['dm-sans','manrope']:
    old=f'assets/fonts/{font}.woff2'
    data=(out/old).read_bytes()
    new=f'assets/fonts/{font}.{hashlib.sha256(data).hexdigest()[:12]}.woff2'
    (out/old).rename(out/new)
    index=index.replace(old,new)
    css=css.replace(old,new)
(out/'styles.css').write_text(css)
for f in ['styles.css','main.js']:
    name=Path(f)
    new=f'{name.stem}.{hashlib.sha256((out/f).read_bytes()).hexdigest()[:12]}{name.suffix}'
    (out/f).rename(out/new)
    index=index.replace('./'+f,'./'+new)
if a.preview:
    index=index.replace('<meta name="viewport"','<meta name="robots" content="noindex, nofollow"><meta name="viewport"',1)
    (out/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
else:
    (out/'CNAME').write_text('www.sberex.com\n')
(out/'index.html').write_text(index)
(out/'.nojekyll').touch()
print(f'Static {"preview" if a.preview else "production"} build: {out}')
