import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm31':('2026-12-31-manha','Bom dia · Quinta-feira, 31 de dezembro','Salmos 65:11',v('PSA',65,[11]),5),
 'n31':('2026-12-31-noite','Boa noite · Quinta-feira, 31 de dezembro','Salmos 33:22',v('PSA',33,[22]),7),
 'm01':('2027-01-01-manha','Bom dia · Sexta-feira, 1º de janeiro','Números 6:24-26',v('NUM',6,[24,25,26]),7),
 'n01':('2027-01-01-noite','Boa noite · Sexta-feira, 1º de janeiro','Salmos 139:5',v('PSA',139,[5]),8),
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
