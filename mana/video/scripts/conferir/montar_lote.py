import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm25':('2026-12-25-manha','Bom dia · Sexta-feira, 25 de dezembro','Lucas 2:14',v('LUK',2,[14]),9),
 'n25':('2026-12-25-noite','Boa noite · Sexta-feira, 25 de dezembro','Salmos 116:7',v('PSA',116,[7]),7),
 'm26':('2026-12-26-manha','Bom dia · Sábado, 26 de dezembro','Tiago 1:17',v('JAS',1,[17]),7),
 'n26':('2026-12-26-noite','Boa noite · Sábado, 26 de dezembro','Salmos 94:19',v('PSA',94,[19]),7),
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
