from pathlib import Path
import re,base64,shutil
r=Path(__file__).resolve().parents[1]
out=r/'dist';out.mkdir(exist_ok=True)
s=(r/'index.html').read_text()
shutil.copyfile(r/'index.html',out/'index.html')
for folder in ['assets','fonts']:shutil.copytree(r/folder,out/folder,dirs_exist_ok=True)
for match in set(re.findall(r"(?:assets|fonts)/[^'\"\s)]+",s)):
 p=r/match
 mime={'.webp':'image/webp','.ttf':'font/ttf','.woff2':'font/woff2'}.get(p.suffix)
 if mime:s=s.replace(match,'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode())
(r/'Semana-Leve.html').write_text(s)
print('Build estático gerado: dist/ e Semana-Leve.html')
