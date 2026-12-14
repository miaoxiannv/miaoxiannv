from pathlib import Path
colors=dict(k='292041',w='fff4d7',o='ffab53',b='ce5945',p='ff8882',a='a1f7ef',t='42caca',d='447ba6',l='c2acff',v='8864c3',g='ffdc73')
icons={
'cat':"""
................
..kk........kk..
..kok......kok..
..kpokkkkkkopk..
..kpoobooobopk..
.kboooobooboobk.
.kooooooooooook.
.kookooooookook.
.kookowwwwokook.
.kppwwwkkwwwppk.
..kowwkwwkwwok..
...kbwwwwwwbk...
....kkkkkkkk....
......kggk......
.......kk.......
................""",
'flask':"""
.....kkkkkk.....
....kwaaaadk....
.....kkkkkk.....
......kwwk......
......kawk..kk..
......kwwk..ka..
.....kawwwk.....
....kwwaaawk....
...kwtttttaak...
..kwatttatttdk..
..kwttttttatdk..
..kattatttttdk..
..kddddddddddk..
...kkkkkkkkkk...
................
................""",
'chest':"""
................
................
...kkkkkkkkkk...
..klwlllllllvk..
.kllkllllllklvk.
.klvkvvvvvvkvvk.
.klvkvvvvvvkvvk.
.kkkkkggggkkkkk.
.koookgkkgkoobk.
.klvkkgoogkkvvk.
.klvkvkkkkvkvvk.
.klvkvvvvvvkvvk.
.kvvkvvvvvvkvvk.
..kkkkkkkkkkkk..
................
................"""}
for name,grid in icons.items():
    paths={}
    for y,row in enumerate(grid.split()):
        assert len(row)==16,(name,row)
        for x,c in enumerate(row):
            if c!='.':paths[c]=paths.get(c,'')+f'M{x} {y}h1v1h-1z'
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 1 16 16" shape-rendering="crispEdges">'
    for c,d in paths.items():
        svg+=f'\n<path fill="#{colors[c]}" d="{d}"/>'
    Path(f'assets/{name}.svg').write_text(svg+'\n</svg>\n')
