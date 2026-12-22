import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm23':('2026-12-23-manha','Bom dia · Quarta-feira, 23 de dezembro','Lucas 1:37',v('LUK',1,[37]),9),
 'n23':('2026-12-23-noite','Boa noite · Quarta-feira, 23 de dezembro','Mateus 5:4',v('MAT',5,[4]),8),
 'm24':('2026-12-24-manha','Bom dia · Quinta-feira, 24 de dezembro','Isaías 9:2',v('ISA',9,[2]),6),
 'n24':('2026-12-24-noite','Boa noite · Quinta-feira, 24 de dezembro','Isaías 9:6',v('ISA',9,[6]),9),
}
k=sys.argv[1]; clipes=sys.argv[2]; quebras=sys.argv[3] if len(sys.argv)>3 else ''; trocas=sys.argv[4] if len(sys.argv)>4 else ''
pasta,etq,ref,txt,g=J[k]
print('BANCO:',txt)
args=['python3','scripts/montar.py',k,pasta,etq,ref,txt,clipes,quebras,'']
if trocas: args.append(trocas)
r=subprocess.run(args,capture_output=True,text=True,env=os.environ)
print(r.stdout); print(r.stderr[-1500:])
if r.returncode==0 and not os.environ.get('SO_GRUPOS'):
    f=f'oracao/{pasta}.json'; p=json.load(open(f)); p['gancho']={'palavras':g}; json.dump(p,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('gancho',g,'ok', [w['p'] for w in p['palavras'][:g]])
