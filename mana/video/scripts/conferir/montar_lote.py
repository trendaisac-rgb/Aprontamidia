import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm19':('2026-12-19-manha','Bom dia · Sábado, 19 de dezembro','Salmos 119:105',v('PSA',119,[105]),11),
 'n19':('2026-12-19-noite','Boa noite · Sábado, 19 de dezembro','Salmos 4:8',v('PSA',4,[8]),10),
 'm20':('2026-12-20-manha','Bom dia · Domingo, 20 de dezembro','2 Timóteo 1:7',v('2TI',1,[7]),9),
 'n20':('2026-12-20-noite','Boa noite · Domingo, 20 de dezembro','Salmos 46:1',v('PSA',46,[1]),11),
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
