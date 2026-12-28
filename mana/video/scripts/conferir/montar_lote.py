import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm29':('2026-12-29-manha','Bom dia · Terça-feira, 29 de dezembro','Salmos 37:23',v('PSA',37,[23]),8),
 'n29':('2026-12-29-noite','Boa noite · Terça-feira, 29 de dezembro','Eclesiastes 3:1',v('ECC',3,[1]),8),
 'm30':('2026-12-30-manha','Bom dia · Quarta-feira, 30 de dezembro','Salmos 39:7',v('PSA',39,[7]),7),
 'n30':('2026-12-30-noite','Boa noite · Quarta-feira, 30 de dezembro','1 João 1:9',v('1JN',1,[9]),9),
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
