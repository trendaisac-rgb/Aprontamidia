# Voz das orações do Maná (Gemini TTS no AI Studio)

Conta: trendaisac@gmail.com, aistudio.google.com/generate-speech, "Create new dialog", Speaker 1 = Lumi.

Estilo da manhã:
Voz feminina brasileira, calma e acolhedora, como quem ora junto com uma amiga logo cedo. Ritmo tranquilo, pausas naturais nas reticências e entre as frases, tom de carinho e esperança, sem dramatizar. Articulação clara, pronunciando todas as sílabas de cada palavra até o fim.

Estilo da noite:
Voz feminina brasileira, calma e acolhedora, mais baixa e mais lenta, como quem fala com alguém antes de dormir. Pausas naturais nas reticências e entre as frases, tom de paz e carinho, sem dramatizar. Articulação clara, pronunciando todas as sílabas de cada palavra até o fim.

No roteiro da voz, escrever "Senhor" (a tela mostra SENHOR, do banco).

Conferência do versículo falado: o whisper erra de forma sistemática futuro em -ei ("ficarei" vira "ficaria"), final -o antes de consoante ("levanto" vira "levanta") e insere "a" entre palavras ("ouça tua" vira "ouça a tua"). Quando os dois modelos discordam, medir os formantes da vogal em dúvida com Praat (pip install praat-parselmouth): [u] tem F1 perto de 250 e F2 perto de 1000; [a] tem F1 acima de 900 nessa voz.

Outros vícios do whisper vistos em 30/11/2026 (todos conferidos no espectrograma, a fala estava certa): tira o -s final antes de consoante sonora ("sejas valente" vira "seja valente"; o [z] aparece claro entre 5 e 9 kHz com vozeamento), acrescenta "-nos" em verbo sem pronome ("alegremos e enchamos" vira "alegremo-nos e enchamo-nos"; não há sílaba a mais na intensidade) e troca "descansais tarde" por "descansar esta tarde". O modelo base também ouve "dormo" por "durmo". Para -s final, medir a energia entre 5 e 9,5 kHz quadro a quadro (fricativa fica perto de 0 dB, vogal abaixo de -20 dB).

Se o container voltar zerado: os clipes saem de scripts/preparar_banco.sh (roda no Mac), a fila de render é scripts/fila.sh e o acabamento em -14 LUFS é scripts/finalizar.sh. O texto do versículo sai do próprio app: mana-biblia/mobile/assets/bible/blivre/<LIVRO>.bjson (lista de capítulos, cada um lista de versículos). Os modelos do whisper (sherpa-onnx small e base) baixam do GitHub em k2-fsa/sherpa-onnx, releases asr-models, para /home/claude/modelos.

Render (7/12/2026): não rodar o whisper (checar_trechos, recorte) enquanto o Remotion renderiza. O navegador do render cai por memória ("Target closed") e a fila fica parada sem erro. E não esperar a fila com `pgrep -f "scripts/fila.sh"` dentro de um `bash -c` que tem esse mesmo texto: o pgrep acha o próprio comando e o laço nunca termina. Enfileirar tudo numa chamada só de scripts/fila.sh.

Piloto da oração em primeira pessoa (7/12/2026): roteiro sem gancho (não pôr `gancho` no props, a legenda já entra no quadro 0), número por extenso no texto da voz ("oito de dezembro", "Salmo cinquenta e nove"), só clipes de paisagem (6 clipes pra ~52 s) e quebras manuais pra legenda não partir frase no meio.

Legenda (12/12/2026): a legenda fora do versículo quebra a linha por volta de 15 ou 16 letras. Bloco como "A semana que vem" ou "essa semana pra ti" deixa uma palavra sozinha na segunda linha ("vem", "ti"). Depois do render, tirar um quadro no meio de cada bloco com 15 letras ou mais e, se sobrar palavra solta, refazer as quebras e renderizar só aquele vídeo.

Clipes do banco que faltavam na lista (vistos em 12/12/2026): manha/12863074 é uma cerca diante do céu rosa do amanhecer, manha/14235938 é uma xícara de café com flores na janela, manha/16676616 são ovelhas pastando, manha/8233932 é uma mulher em pose de ioga diante do mar (não usar em oração) e noite/6227239 é uma vela no escuro. O manha/5199836 mostra uma mulher lendo a Bíblia aberta sobre a mesa, não orando.

Clipes da noite com armadilha (vistos em 14/12/2026): noite/6227239 começa como vela calma e vira labareda depois de 3,5 s, não usar. noite/7593903 mostra a mulher dormindo só até 4,5 s, depois ela acorda e pega o despertador, então não serve pra trecho longo nem pro final. noite/6718232 fica na mulher dormindo até uns 6 s e depois a câmera sai dela. noite/20393311 são velas numa janela com luz de dia lá fora.

Versículo com imperativo antigo (14/12/2026): em "Ficai quietos, e sabei que eu sou Deus" (Salmos 46:10) os dois modelos ouviram "ficar" e "saber" em três tomadas seguidas. A medida no áudio apontava pro ditongo, mas curto demais pra cravar. Troquei o versículo. Quando a forma em "ai" ou "ei" vier colada em consoante, preferir outro versículo.

Quadro solto antes do render (16/12/2026): dá pra tirar um quadro só, em uns 25 s, com `npx remotion still src/index.ts Oracao saida.png --props=oracao/<p>.json --frame=<segundo x 30> --browser-executable=$REMOTION_BROWSER --log=error`. Serve pra conferir legenda com 15 letras ou mais antes de gastar 5 minutos de render. No AI Studio o áudio agora sai em 1 ou 2 segundos e começa a tocar sozinho no Mac... pausar logo pelo botão com aria-label "Pause".

Futuro em "rei" (16/12/2026): "apresentarei" e "ficarei" (Salmos 5:3) dão pra conferir, porque a sílaba "rei" é inteira e tônica. No áudio aparece uma vogal [e] de uns 150 ms depois do [r], mais forte que a anterior. É diferente de "Ficai" e "sabei", onde a diferença pro infinitivo é só o ditongo.

Correção de clipe (16/12/2026): manha/12157798 não é café na janela. É o sol nascendo sobre um campo com neblina. O café na janela é só o manha/14280154 (7,5 s). manha/13265115 é uma cortina com a luz laranja do amanhecer (7,3 s), manha/6860448 são mãos sobre uma Bíblia aberta na cama e manha/12212769 é capim com orvalho contra o sol.

AI Studio, campo de estilo (18/12/2026): depois de digitar o estilo, fechar a caixa clicando num ponto vazio bem à direita, perto de (950,520) numa janela de 1470 de largura. O clique em (700,440) cai em cima da lista de estilos prontos e troca o estilo por "Promote" sem avisar. Conferir que o botão do estilo mostra "Voz feminina br..." antes de rodar.

Vício novo do whisper base (18/12/2026): em "me fazes descansar" (Salmos 4:8) o modelo base ouviu "me faz descansar" nas duas tomadas, e o small ouviu "fazes" em todas as passagens. No áudio aparece chiado, depois um trecho com voz e formantes de [i] (F1 perto de 320, F2 perto de 1950, uns 10 dB mais forte) e de novo chiado antes do [d]. São duas sibilantes com vogal no meio, então é "fazes". Em "socorro oportuno" (Salmos 46:1) a primeira tomada saiu embolada ("o portão no") e a segunda saiu limpa... vale regerar quando a frase tem vogais iguais coladas.

Ferramentas de conferência (18/12/2026): ficaram guardadas em scripts/conferir, porque a pasta temporária pode sumir. recorte.py transcreve um trecho com os dois modelos (`python3 -I scripts/conferir/recorte.py voz.wav 5.1:9.4`), runs.py resume o trecho em vogal, chiado e silêncio com os formantes, fino.py mostra quadro a quadro, folha.sh monta a folha de 18 quadros e montar_lote.py é o molde do lote (trocar o dicionário J a cada lote). A lista de clipes com duração e armadilhas está em scripts/CLIPES.md.

AI Studio com a janela em outro tamanho (20/12/2026): a janela do Chrome veio com 1200 por 672 e as coordenadas fixas de 1470 não valem. O que funciona em qualquer tamanho: achar "Create new dialog", "Open voice settings" e "Lumi" com a busca de elementos, abrir o estilo clicando por JavaScript no botão cujo texto começa com "Style" (ou com "Voz feminina" depois que o estilo já foi escrito), focar os campos por JavaScript (placeholder com "voice style" e com "gasp") e ler por JavaScript a posição do Run e do Download. Com 1200 de largura o Run fica em (841,636), o Download em (635,636) e o ponto vazio pra fechar a caixa de estilo em (820,480). Depois de pausar, esperar 1 s antes de ler a posição do Download... durante a geração ele fica uns 16 px mais à direita e o clique erra.

Futuro em "ão" na terceira pessoa (20/12/2026): em "colherão" (Salmos 126:5) o base ouviu "colheram" na primeira tomada e o small ouviu "colheram" na segunda. Medindo, a duração apontava pra "rão" e o tom apontava pra "lhe", sem dar pra cravar. Troquei pelo versículo seguinte, Salmos 126:6, que diz "voltará" e passou nos dois modelos. Evitar versículo em que a palavra principal é futuro em "ão" (colherão, herdarão, verão), porque passado e futuro só diferem na tônica. Futuro em "rá" e em "rei" passa bem. No mesmo áudio os dois modelos ouviram "com o semente": a vogal de "com" mede 120 ms num pulso só, então é "com semente" e o "o" é o vício de inventar vogal solta.

Mac fora do ar (20/12/2026): se a ponte responde "not connected" e o Chrome responde "extension is not connected", não tem como gerar voz. O que dá pra fazer da nuvem: números do Metricool, versículos, roteiros em .tmp e escolha de clipes. Avisar o Doug uma vez só, com notificação, e marcar tentativas com send_later levando os roteiros no texto do lembrete. Nesse dia o Mac voltou às 19:00 e o lote saiu a tempo.

Notas de 22/12/2026: versículo comprido demais deixa a voz da noite lenta. Isaías 9:6 tem 31 palavras e a primeira tomada deu 39,8 s... a segunda deu 36 s e saiu mais limpa ("Conselheiro" certo nos dois modelos, na primeira o small escrevia "Conceleiro"). Quando o versículo passa de 25 palavras, encurtar o resto do roteiro e gerar duas tomadas de saída. A voz às vezes solta uma respiração entre frases (uns 20 dB abaixo da fala). O alinhador cria um trecho pra ela e o whisper escreve algo como "[S"... tirar esse trecho do alinhado.json antes do realinhar.py, senão a contagem de trechos não fecha. Em "habitavam em terra" (Isaías 9:2) o base ouviu "habitavam a terra": entre "vam" e o "t" tem 100 ms com F1 perto de 260 e F2 subindo de 1500 pra 2250, que é "em".

Carrossel do TikTok (22/12/2026): não é o aviso de conteúdo de IA. O carrossel de 21/12 às 20:00 publicou com o mesmo aviso ligado e os mesmos 5 jpeg dos que falharam com erro 40002 (19/12 de manhã e de noite, 20/12 de manhã e de noite, 21/12 de manhã). A falha é intermitente e não aparece diferença no que foi agendado. As imagens ficam em static.metricool.com, que este ambiente não alcança, então não deu pra medir tamanho e proporção.
