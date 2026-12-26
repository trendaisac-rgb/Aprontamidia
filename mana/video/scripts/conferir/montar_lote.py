import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm27':('2026-12-27-manha','Bom dia · Domingo, 27 de dezembro','Hebreus 13:8',v('HEB',13,[8]),8),
 'n27':('2026-12-27-noite','Boa noite · Domingo, 27 de dezembro','Salmos 121:8',v('PSA',121,[8]),9),
 'm28':('2026-12-28-manha','Bom dia · Segunda-feira, 28 de dezembro','2 Coríntios 5:17',v('2CO',5,[17]),9),
 'n28':('2026-12-28-noite','Boa noite · Segunda-feira, 28 de dezembro','Isaías 40:29',v('ISA',40,[29]),7),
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
