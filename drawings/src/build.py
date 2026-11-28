import sys, importlib
sys.path.insert(0, '.')
names = sys.argv[1:]
mods = {'cover':('sheet_cover','cover_sheet'),'plan':('sheet_plan','plan_sheet'),'roof':('sheet_roof','roof_sheet'),
        'elev':('sheet_elev','elev_sheet'),'sect':('sheet_sect','sect_sheet')}
order = ['cover','plan','roof','elev','sect']
pages = []
for n in order:
    if names and n not in names: continue
    m, f = mods[n]
    svg = getattr(importlib.import_module(m), f)()
    open(f'out/{n}.svg','w').write(svg)
    pages.append(svg)
html = '<!doctype html><html><head><meta charset="utf-8"><style>@page{size:420mm 297mm;margin:0}body{margin:0}.pg{width:420mm;height:297mm;page-break-after:always;overflow:hidden}.pg:last-child{page-break-after:auto}svg{display:block}</style></head><body>' + ''.join(f'<div class="pg">{p}</div>' for p in pages) + '</body></html>'
open('out/set.html','w').write(html)
