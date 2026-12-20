# Builds the GitHub Pages site from the page source C:/dev/panomem_page (Claude 2026-12-20):
# index.html = page wrapped with doctype/head/body; media copied without any PDF.
import os, shutil
SRC = 'C:/dev/panomem_page'; DST = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
i = s.index('<title>'); j = s.index('</style>') + len('</style>')
head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<meta name="description" content="PanoMem: panoramic memory and coverage-aware look selection for active object search with a single wrist camera.">\n'
        '<link rel="icon" href="media/tku_emblem.png">\n'
        '<style>*,*::before,*::after{box-sizing:border-box}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')
out = head + s[i:j] + '\n</head>\n<body>\n' + s[j:].lstrip('\n') + '\n</body>\n</html>\n'
open(os.path.join(DST, 'index.html'), 'w', encoding='utf-8', newline='\n').write(out)
md = os.path.join(DST, 'media'); shutil.rmtree(md, ignore_errors=True); os.makedirs(md)
n = 0
for f in os.listdir(os.path.join(SRC, 'media')):
    if f.lower().endswith('.pdf'): continue
    shutil.copy(os.path.join(SRC, 'media', f), os.path.join(md, f)); n += 1
print('index', len(out), 'media files', n)
