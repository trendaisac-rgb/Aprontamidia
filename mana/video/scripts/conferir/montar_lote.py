import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm21':('2026-12-21-manha','Bom dia · Segunda-feira, 21 de dezembro','Isaías 26:3',v('ISA',26,[3]),8),
 'n21':('2026-12-21-noite','Boa noite · Segunda-feira, 21 de dezembro','Salmos 126:6',v('PSA',126,[6]),7),
 'm22':('2026-12-22-manha','Bom dia · Terça-feira, 22 de dezembro','Provérbios 18:10',v('PRO',18,[10]),9),
 'n22':('2026-12-22-noite','Boa noite · Terça-feira, 22 de dezembro','Salmos 147:3',v('PSA',147,[3]),7),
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
