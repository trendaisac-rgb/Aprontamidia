# Monta os 3 posts do Metricool (IG+FB Reel, TikTok, YouTube short) de um narrado.
# uso: python3 scripts/posts_oracao.py <pasta> <arquivo.json com p, hora, gancho, ref, cta, turno, dia, tag, yt, yttag, alt>
import json,sys
R='https://raw.githubusercontent.com/trendaisac-rgb/aprontamidia/main/mana/videos/oracao/'
P={x['p']:x for x in json.load(open(sys.argv[2] if len(sys.argv)>2 else '.tmp/posts.json'))}
x=P[sys.argv[1]]; noite=x['turno']=='noite'
fim='terminar o dia em paz' if noite else 'começar o dia com uma oração'
corpo=f"{x['gancho']}\n\n{x['ref']}.\n\nSe você recebe, escreve amém. {x['cta']}"
h1=(f"#boanoite #oracaodanoite #{x['dia']} #palavradedeus #deus #fe {x['tag']}" if noite else f"#bomdia #oracaodamanha #{x['dia']} #palavradedeus #deus #fe {x['tag']}")
pd={'dateTime':x['hora'],'timezone':'America/Sao_Paulo'}
base=dict(autoPublish=True,draft=False,descendants=[],firstCommentText='',hasNotReadNotes=False,shortener=False,smartLinkData={'ids':[]},publicationDate=pd,media=[R+x['p']+'.mp4'])
ig=dict(base,text=f"{corpo}\n\nSiga @mana.biblia.app pra {fim}.\n\n{h1}",providers=[{'network':'facebook'},{'network':'instagram'}],mediaAltText=[x['alt']],videoThumbnailUrl=R+x['p']+'-capa.jpg',
        facebookData={'type':'REEL'},instagramData={'type':'REEL','showReelOnFeed':True,'isAiGenerated':True})
tt=dict(base,text=f"{corpo}\n\n{h1}",providers=[{'network':'tiktok'}],mediaAltText=[x['alt']],videoThumbnailUrl=R+x['p']+'-capa.jpg',
        tiktokData={'privacyOption':'PUBLIC_TO_EVERYONE','commercialContentOwnBrand':True,'title':x['gancho'].rstrip('.'),'photoCoverIndex':0,'isAigc':True})
yt=dict(base,text=f"{corpo}\n\nInscreva-se pra {fim}.\n\nManá. A Bíblia no seu feed. Grátis para ler na App Store e no Google Play.\n\n"+("#oracaodanoite #boanoite #biblia" if noite else "#oracaodamanha #bomdia #biblia"),
        providers=[{'network':'youtube'}],youtubeData={'title':x['yt'],'type':'short','privacy':'public','tags':['oração da noite' if noite else 'oração da manhã','boa noite' if noite else 'bom dia','oração','Bíblia',x['yttag'],'palavra de Deus','fé'],'category':'PEOPLE_BLOGS','madeForKids':False,'isAiGeneratedContent':True})
print(json.dumps({'ig':ig,'tt':tt,'yt':yt},ensure_ascii=False))
