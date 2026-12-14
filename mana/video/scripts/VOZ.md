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
