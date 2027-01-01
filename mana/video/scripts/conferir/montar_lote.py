import json, subprocess, sys, os
B='/home/claude/mana-biblia/mobile/assets/bible/blivre/'
def v(book,c,vs): 
    d=json.load(open(B+book+'.bjson')); return ' '.join(d[c-1][x-1] for x in vs)
J={
 'm02':('2027-01-02-manha','Bom dia · Sábado, 2 de janeiro','Provérbios 4:18',v('PRO',4,[18]),9),
 'n02':('2027-01-02-noite','Boa noite · Sábado, 2 de janeiro','Salmos 62:1',v('PSA',62,[1]),9),
 'm03':('2027-01-03-manha','Bom dia · Domingo, 3 de janeiro','Salmos 16:11',v('PSA',16,[11]),7),
 'n03':('2027-01-03-noite','Boa noite · Domingo, 3 de janeiro','Isaías 41:13',v('ISA',41,[13]),6),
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
