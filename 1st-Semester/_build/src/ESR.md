# A. Orientação

!!! obj "O que este dossier te dá"
    - Um **mapa único** da matéria de ESR (4 blocos), ligado às fontes da tua pasta `ESR/`.
    - A explicação de cada tema em **unidades curtas**, com o que é {{E}}, {{I}} ou {{C}}.
    - O padrão das provas que encontrei e exercícios resolvidos. As soluções estão separadas das perguntas.
    - Fichas de revisão de 1 página por bloco (parte F).

## A1. Informação da prova

| Item | Valor | Origem |
|---|---|---|
| Data | **Segunda-feira, 14/12/2026, 17:00–20:00** (3 h) | Indicada por ti |
| Peso | Teórica (T) **50 %**, com nota mínima **8,0**; TP **50 %**, com nota mínima **10** (TP1 20 %, TP2 80 %) | {{EXP}} [S0, p. 10] |
| Formato | V/F com desconto (cada resposta errada desconta meia certa), uma pergunta de esquemas de multicast, uma de contas C/S vs P2P em V/F e uma de desenvolvimento | {{PAD}}, com base num único relato de aluno [T1] |
| Material permitido | Não encontrado nas fontes | ❓ |

!!! warn "Até onde vai o que sabemos sobre o formato"
    O formato acima vem de **um único relato informal** de um aluno ("não me lembro bem das perguntas") [T1]. Nenhuma prova oficial de ESR foi encontrada na pasta. As fichas de autoavaliação [AA1–AA4] são o material de treino oficial. Por isso, trata a parte D como uma **hipótese de trabalho**: não é uma garantia.

## A2. Códigos das fontes (usados nas citações)

| Código | Ficheiro (pasta `ESR/`) | Conteúdo |
|---|---|---|
| S0 | `0-ESR-26-27-Course-Presentation.pdf` | Programa, avaliação, bibliografia |
| S1 | `1-ESR-Chapter_2_V7_02-.pdf` (62 p.) | Camada de aplicação (Kurose cap. 2): C/S vs P2P, BitTorrent, vídeo, DASH, CDN, sockets |
| S2 | `2-ESR-Multicast-26-27.pdf` (30 p.) | IGMP/MLD, árvores, RPF, PIM-SM, PIM-DM |
| S3 | `3-ESR-Chapter_9_V7.0.pdf` (62 p.) | Multimédia (Kurose cap. 9): áudio/vídeo, streaming, VoIP, RTP/RTCP, SIP |
| S4 | `4-ESR-SIP-RTP-SCTP-QUIC.pdf` (78 p.) | SIP em detalhe, RTP/RTCP, SCTP, QUIC, HTTP/3 |
| AA1–AA4 | `Testes de Estudo/ESR-Auto-Assessment{1..4}-25-26.pdf` | Fichas de autoavaliação 25/26 (as versões 22/23 estão em `Teste/`) |
| T1 | `Teste/Teste redes.pdf` | Relato de um aluno sobre um teste anterior (não oficial) |
| T2 | `Teste/image.png` | Pergunta de quiz Kurose 2.7-5 (sockets) |
| R1, R2 | `Teste/ESR.pdf`, `Teste/ResumosTesteV2.pdf` | Resumos de terceiros (secundários) |
| TP1, TP2 | `TP1/ESR-TP1-26-27-PT.pdf`, `TP2/ESR-TP2-26-27.pdf` | Enunciados práticos |

Nota: os números de página referem-se à **página do PDF**, que nem sempre coincide com o número impresso no diapositivo.

## A3. Mapa global (vê isto primeiro)

<figure>
<svg width="720" height="300" viewBox="0 0 720 300" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial" font-size="12">
<rect x="10" y="10" width="340" height="130" rx="10" fill="#eef4ff" stroke="#1f5fbf" stroke-width="2"/>
<text x="25" y="35" font-weight="bold" font-size="14" fill="#1f5fbf">1 · Paradigmas aplicacionais [S1]</text>
<text x="25" y="58">• Cliente-servidor vs P2P · sockets</text>
<text x="25" y="78">• Requisitos de transporte · TCP vs UDP</text>
<text x="25" y="98">• Distribuição de ficheiros (contas!) · BitTorrent</text>
<text x="25" y="118">• Vídeo, DASH, CDN (enter deep / bring home)</text>
<rect x="370" y="10" width="340" height="130" rx="10" fill="#ecf8f1" stroke="#1d7a46" stroke-width="2"/>
<text x="385" y="35" font-weight="bold" font-size="14" fill="#1d7a46">2 · Serviços multimédia [S3]</text>
<text x="385" y="58">• Digitalização de áudio · compressão de vídeo</text>
<text x="385" y="78">• 3 categorias de aplicações</text>
<text x="385" y="98">• Streaming: buffering, UDP vs HTTP, DASH</text>
<text x="385" y="118">• VoIP: playout, FEC, interleaving · Skype</text>
<rect x="10" y="160" width="340" height="130" rx="10" fill="#f4efff" stroke="#6b3fb5" stroke-width="2"/>
<text x="25" y="185" font-weight="bold" font-size="14" fill="#6b3fb5">3 · Transporte e sinalização [S3, S4]</text>
<text x="25" y="208">• RTP / RTCP (cabeçalho, timestamps, 5 %)</text>
<text x="25" y="228">• SIP (entidades, métodos, códigos) · H.323</text>
<text x="25" y="248">• SCTP (multistreaming, multihoming, cookie)</text>
<text x="25" y="268">• QUIC · HTTP/1.1 vs 2 vs 3</text>
<rect x="370" y="160" width="340" height="130" rx="10" fill="#fff3ea" stroke="#b5470b" stroke-width="2"/>
<text x="385" y="185" font-weight="bold" font-size="14" fill="#b5470b">4 · Comunicação em grupo [S2]</text>
<text x="385" y="208">• IGMP (v1/v2/v3) · MLD · ASM vs SSM</text>
<text x="385" y="228">• Árvores por fonte (S,G) vs partilhadas (*,G)</text>
<text x="385" y="248">• RPF · opt-in vs opt-out</text>
<text x="385" y="268">• PIM-SM (RP) vs PIM-DM (flood &amp; prune)</text>
</svg>
<figcaption>Os 4 blocos coincidem com os 4 pontos do programa [S0, p. 8] e com as 4 fichas de autoavaliação.</figcaption>
</figure>

| Bloco | Ficha | Prioridade | Porquê |
|---|---|---|---|
| 1. Paradigmas + distribuição de ficheiros | AA1 | {{E}} | O relato [T1] tem uma pergunta inteira de contas C/S vs P2P, e a AA1 também tem |
| 4. Multicast (árvores, PIM) | AA2 | {{E}} | O relato [T1] tem uma pergunta de **esquemas** com 3 alíneas, que vale muito tempo |
| 3. RTP/RTCP, SIP, SCTP, QUIC | AA4 (e AA3 para SIP) | {{E}} | Muitos V/F no relato [T1] e uma pergunta de desenvolvimento sobre QUIC/SCTP |
| 2. Streaming, VoIP, FEC | AA3 | {{I}} | V/F sobre FEC, interleaving e DASH [T1] |
| Programação de sockets | (T2) | {{C}} | Só aparece um item de quiz [T2] |

!!! miss "O que não encontrei"
    - Prova oficial ou enunciado oficial de exame de ESR (há apenas o relato T1).
    - Soluções oficiais das fichas AA1–AA4. As resoluções deste dossier são **propostas minhas**, feitas a partir dos diapositivos.
    - Os diapositivos 25–26 de multicast (detalhe de PIM-SM: Register e mudança para SPT) não tinham texto extraível. Esse detalhe vem do conhecimento padrão e está marcado com {{COMP}}.
    - Regras sobre material permitido no exame.

## A4. Como estudar hoje (15:00–16:30)

| Hora | Tarefa | Saída concreta |
|---|---|---|
| 15:00–15:10 | Ler A3 (mapa) e D1 (formato) | Saber o que cai |
| 15:10–15:35 | B1.4 (fórmulas de distribuição) e exercício E1.1 | Tabela C/S vs P2P preenchida |
| 15:35–16:05 | B5 (multicast) e o método C3 | Saber desenhar PIM-SM vs PIM-DM |
| 16:05–16:25 | Os 12 V/F de E2.1, sem ver as soluções; depois corrigir | Lista de erros |
| 16:25–16:30 | Anotar 3 dúvidas para a próxima sessão | Lista curta |

# B. Explicação por tema

!!! obj "Objetivos da parte B"
    No fim deves conseguir explicar cada conceito por palavras tuas, fazer as contas de distribuição e de débitos, e desenhar árvores multicast.

## B1. Paradigmas de aplicações em rede {{E}}

### B1.1 Cliente-servidor vs peer-to-peer

!!! def "Cliente-servidor (C/S)"
    O **servidor** é um host sempre ligado, com endereço IP permanente, e normalmente fica num centro de dados para escalar. Os **clientes** comunicam com o servidor, podem ter IP dinâmico e **não comunicam diretamente entre si** [S1, p. 6].

!!! def "Peer-to-peer (P2P)"
    Não há servidor sempre ligado. Sistemas terminais arbitrários comunicam diretamente, e cada peer pede serviço a outros peers e presta-lhes serviço. Daí a **autoescalabilidade**: novos peers trazem nova capacidade e também nova procura. Os peers ligam-se de forma intermitente e mudam de IP, por isso a gestão é complexa [S1, p. 6].

| | Cliente-servidor | P2P |
|---|---|---|
| Escalabilidade | Limitada pelo servidor (upload `u_s`) | Cresce com o número de peers |
| Gestão / controlo | Simples e centralizada | Complexa; peers voláteis |
| Ponto único de falha | Sim | Não |
| Segurança / confiança | Mais fácil de controlar | Mais difícil (peers não confiáveis) |
| Exemplos | Web, e-mail, streaming via CDN | BitTorrent, Skype original (híbrido) |

### B1.2 Sockets e endereçamento de processos

- Um **socket** é a "porta" entre o processo e a camada de transporte [S1, p. 11].
- Um processo é identificado por **IP + porta** [S1].
- **TCP**: o servidor faz `listen()` e `accept()`, e `accept()` cria um **novo socket** dedicado a cada cliente. O cliente faz `connect()` [S1, p. 53].
- **UDP**: não há ligação; usa-se `sendto()` / `recvfrom()`, e o endereço de destino vai em cada datagrama [S1, p. 48].

!!! warn "Armadilha clássica (V/F do relato [T1])"
    "Dois processos podem usar a mesma porta se um usar UDP e o outro TCP": **verdadeiro**. Os espaços de portas TCP e UDP são independentes, porque o *socket* é identificado também pelo protocolo. Exemplo: o DNS usa a porta 53 tanto em UDP como em TCP. {{COMP}}

!!! ex "Quiz Kurose 2.7-5 [T2]"
    O que faz `connect()` num cliente TCP? A resposta marcada foi: *cria um novo socket no cliente e liga-o ao servidor*.

### B1.3 Requisitos das aplicações face ao transporte {{E}}

Esta tabela é a base da pergunta 2 da AA1. Os valores vêm de [S1, p. 15] (Kurose, Fig. 2.4).

| Aplicação | Perda de dados | Débito | Sensível ao tempo |
|---|---|---|---|
| Transferência de ficheiros, e-mail, Web | Sem perdas | Elástico | Não |
| Áudio/vídeo em tempo real (VoIP, videoconferência) | Tolerante | Áudio 5 kbps–1 Mbps; vídeo 10 kbps–5 Mbps | Sim, ~100 ms |
| Áudio/vídeo armazenado (streaming) | Tolerante | Idem | Sim, alguns segundos |
| Jogos interativos | Tolerante | Alguns kbps ou mais | Sim, ~100 ms |
| Mensagens de texto | Sem perdas | Elástico | Sim e não |

!!! key "TCP vs UDP em 4 linhas"
    - **TCP**: fiável, entrega ordenada, controlo de fluxo e de congestionamento, orientado à ligação. **Não** garante atraso, débito mínimo nem segurança [S1].
    - **UDP**: não fiável, sem ligação, sem controlo de congestionamento, sem garantias de tempo [S1].
    - A segurança vem do **TLS**, que corre por cima do TCP [S1].
    - O UDP é usado por multimédia porque *não atrasa* com retransmissões e controlo de congestionamento, e a aplicação decide o que fazer com as perdas.

### B1.4 Distribuição de ficheiros: C/S vs P2P {{E}}

!!! def "Fórmulas (Kurose) [S1, p. 22–23]"
    - Notação: `F` é o tamanho do ficheiro, `N` o número de clientes, `u_s` o upload do servidor, `u_i` o upload do peer i, `d_i` o download do peer i e `d_min = min(d_i)`.
    - **Cliente-servidor**: **D_cs ≥ max{ N·F / u_s , F / d_min }**
    - **P2P**: **D_P2P ≥ max{ F / u_s , F / d_min , N·F / (u_s + Σu_i) }**

Leitura de cada termo:

- **N·F/u_s**: o servidor tem de enviar N cópias e é o estrangulamento. Cresce **linearmente** com N.
- **F/d_min**: o cliente mais lento tem de descarregar o ficheiro inteiro.
- **F/u_s** (só P2P): o servidor tem de enviar **pelo menos uma** cópia para "semear".
- **N·F/(u_s+Σu_i)**: no total há N·F bits para entregar, e a capacidade total de upload é a do servidor somada à de todos os peers.

!!! warn "Unidades (a AA1 avisa explicitamente)"
    - "1 kbit de dados = **1024 bits**; um débito de 1 kbps = **1000 bits/s**" [AA1].
    - Assim, F = 4 Gbits = 4 × 1024³ = **4 294 967 296 bits**, mas u_s = 2 Gbps = **2 × 10⁹ bit/s**.
    - Num V/F, confirma sempre qual é o termo dominante (o máximo).

!!! key "Conclusões que o professor espera"
    - Em **C/S**, o upload dos clientes **não** influencia o tempo. Isto é um V/F do relato [T1].
    - Em P2P, o tempo cresce **muito mais devagar** com N. Para N pequeno, os dois modelos podem dar o mesmo valor, porque F/d_min domina.
    - "P2P é sempre **estritamente** mais rápido" é **falso**: para N pequeno o limite pode coincidir. Repara que a fórmula usa ≥, ou seja, é um **limite inferior**.

### B1.5 BitTorrent {{I}}

- **Torrent**: o *grupo de peers* que troca *chunks* de um ficheiro. **Tracker**: o servidor que regista os peers participantes [S1, p. 26–27].
- **Chunks** de 256 kb [S1].
- Quem chega pede ao tracker uma lista de peers e liga-se a um subconjunto, os "vizinhos" [S1].
- **Pedir chunks**: primeiro os **mais raros** (*rarest first*) [S1, p. 28].
- **Enviar chunks (tit-for-tat)** [S1, p. 28–29]:
    - envia aos **4 peers** que lhe enviam a maior taxa, com reavaliação a cada **10 s**;
    - a cada **30 s** escolhe um peer aleatório (*optimistic unchoke*).

!!! warn "V/F do relato [T1]"
    "A um conjunto de PCs chama-se *trackers*" é **falso**: o conjunto de peers é o **torrent**, e o tracker é o servidor que o regista.

### B1.6 Vídeo, DASH e CDN {{E}}

- **Vídeo** é uma sequência de imagens (por exemplo 24 ou 30 por segundo) [S1, p. 32–33]. A codificação explora dois tipos de redundância:
    - **espacial**, dentro da imagem;
    - **temporal**, entre imagens consecutivas.
- **CBR vs VBR**: a taxa de codificação é fixa (CBR) ou varia com a quantidade de mudança (VBR). Exemplos de taxas: MPEG-1 ~1,5 Mbps, MPEG-2 3–6 Mbps, MPEG-4 64 kbps–12 Mbps [S1].
- **DASH** (*Dynamic Adaptive Streaming over HTTP*) [S1, p. 35–36]:
    - o servidor divide o vídeo em **chunks**, cada um codificado a **várias taxas**, e descreve-os num **manifest** (URLs por taxa);
    - o **cliente** mede a largura de banda e escolhe, chunk a chunk, a taxa máxima sustentável. A "inteligência" está no cliente: decide *quando* pedir, *que taxa* e *a que servidor*.
- **CDN**: guarda cópias do conteúdo em muitos locais geográficos [S1, p. 38]. Há duas filosofias:
    - **Enter deep** (ex. Akamai): muitos clusters pequenos **dentro das redes de acesso** dos ISP. O utilizador fica mais próximo, com menos atraso e mais débito, mas a gestão e a manutenção são mais difíceis.
    - **Bring home** (ex. Limelight): poucos clusters grandes em **IXP / POPs**. A gestão é mais simples, mas o utilizador fica mais longe.
- **Redirecionamento por DNS (KingCDN)**: o DNS do fornecedor devolve um nome da CDN, e o DNS autoritativo da CDN escolhe o cluster [S1, p. 41]. O caso Netflix aparece em [S1, p. 42].

!!! warn "V/F do relato [T1]"
    "*Enter deep* é a melhor forma de escalar vídeo": como afirmação absoluta é **falso**, porque é um **compromisso**. Ganha em proximidade e desempenho e perde em gestão e manutenção. {{INF}} sobre a formulação exata da pergunta, que o relato não reproduz.

## B2. Serviços multimédia {{E}}

### B2.1 Áudio e vídeo digital

- **Áudio** [S3, p. 3–4]:
    - amostragem a uma taxa constante, com **quantização** de cada amostra em 2ⁿ níveis;
    - **débito = amostras/s × bits/amostra**;
    - exemplos: 8000 amostras/s × 8 bits = **64 kbps** (telefone); CD 44 100 amostras/s × 16 bits × 2 canais ≈ **1,411 Mbps**; MP3 96/128/160 kbps; G.711 64 kbps; G.723.1 5,3 kbps [S3].
- Com **1024 níveis** são precisos log₂1024 = **10 bits** por amostra (AA3).

### B2.2 Três categorias de aplicações multimédia [S3, p. 8] {{E}}

1. **Streaming de áudio/vídeo armazenado**. Exemplos: Netflix, YouTube.
    - A reprodução começa antes do download completo.
    - Há interatividade (pausa, avanço).
    - É preciso reprodução contínua.
2. **Voz/vídeo conversacional sobre IP**. Exemplos: VoIP, Teams, Zoom.
    - É muito sensível ao atraso: menos de 150 ms é bom, mais de 400 ms é mau.
    - Tolera alguma perda.
3. **Streaming de áudio/vídeo em direto**. Exemplos: desporto em direto, Twitch.
    - Pode haver muitos recetores, por isso usa-se CDN ou multicast.
    - O atraso tolerado é de alguns segundos (até cerca de 10 s).

### B2.3 Streaming de vídeo armazenado {{E}}

!!! def "Buffering do lado do cliente [S3, p. 11–14]"
    O cliente acumula vídeo num buffer antes de começar a reproduzir, para absorver o **jitter** (a variação do atraso). Seja `Q` o limiar de arranque, `x` a taxa média de chegada e `r` a taxa de reprodução:

    - se **x < r**, o buffer acaba por esvaziar e há congelamentos;
    - se **x > r**, o buffer não esvazia, desde que o atraso inicial absorva a variação;
    - atraso inicial maior significa menos congelamentos, mas mais espera.

!!! ex "Cálculo do atraso inicial (AA3)"
    O servidor envia a taxa constante de 2 Mbps e a reprodução começa após 8 Mbits. Atraso inicial = 8 Mbit ÷ 2 Mbps = **4 s**, assumindo que a rede entrega à mesma taxa.

| | Streaming sobre UDP | Streaming sobre HTTP/TCP |
|---|---|---|
| Taxa de envio | Igual à taxa de consumo, sem controlo de congestionamento | Ditada pelo TCP (varia; precisa de buffer maior) |
| Buffer | Pequeno (2–5 s) | Maior |
| Problemas | Precisa de servidor de controlo (RTSP); **firewalls bloqueiam UDP**; sem adaptação à largura de banda; perdas sem recuperação | Retransmissões e oscilações do TCP; mais atraso inicial |
| Vantagens | Baixo atraso | Atravessa firewalls e NAT, reutiliza servidores e caches HTTP, CDN; base do DASH |

Fontes: [S3, p. 15–21]. Os inconvenientes do UDP respondem diretamente à AA3 (Streaming, Q2).

### B2.4 VoIP {{E}}

- **Limites de atraso** [S3, p. 24–25]: < 150 ms é bom; > 400 ms é mau. Contam todos os atrasos: rede, processamento e playout.
- **Pacotização típica**: blocos (chunks) de **20 ms**. A 64 kbps são **160 bytes** por bloco, mais o cabeçalho [S3].
- **Tipos de perda**:
    - perda na rede (*network loss*);
    - perda por atraso: o pacote chega depois do instante de reprodução (*delay loss*).
- **Tolerância**: perdas de 1–10 % ainda podem ser escondidas [S3, p. 25].

!!! def "Atraso de reprodução (playout) [S3, p. 28–32]"
    - **Fixo**: o bloco com timestamp t é reproduzido em **t + q**. Se q for grande há menos perdas e mais atraso; se for pequeno, o contrário.
    - **Adaptativo**: estima-se o atraso médio e a sua variação, com médias móveis exponenciais:
        - dᵢ = (1−α)·dᵢ₋₁ + α·(rᵢ − tᵢ)
        - vᵢ = (1−β)·vᵢ₋₁ + β·|rᵢ − tᵢ − dᵢ|
    - O **primeiro pacote de cada *talk spurt*** é reproduzido em **pᵢ = tᵢ + dᵢ + K·vᵢ**. Os seguintes mantêm o espaçamento do emissor.
    - O ajuste é feito nos **silêncios**, que se detetam pelos timestamps e pelos números de sequência.

**Recuperação de perdas** [S3, p. 33–35]. Esta é a pergunta 2 de VoIP na AA3.

| Técnica | Como funciona | Custo |
|---|---|---|
| **FEC simples (XOR)** | Por cada n blocos envia 1 bloco redundante (o XOR dos n) | Débito sobe **1/n**. Recupera **1** perda em cada n+1 blocos. Aumenta o atraso de playout |
| **FEC "piggyback"** | Cada pacote leva o bloco n em qualidade nominal e o bloco n−1 em **baixa qualidade** (ex.: PCM 64k + GSM 13k) | Pouco débito extra. Cobre perdas **não consecutivas**. Generaliza-se juntando os blocos n−1 e n−2 |
| **Interleaving** | Cada bloco de 20 ms é dividido em unidades de 5 ms, e cada pacote leva unidades de blocos diferentes | **Sem redundância (sem overhead de débito)**, mas **aumenta a latência** |
| Retransmissão (ACK/NAK) | — | Custa cerca de 1 RTT; normalmente demasiado lento |

!!! warn "V/F do relato [T1] sobre FEC e interleaving"
    - "Com interleaving não existe overhead": **verdadeiro quanto ao débito**, porque não há redundância [S3, p. 35]. O custo é a **latência**. Lê com cuidado se a pergunta fala de *overhead* ou de *atraso*.
    - "Piggyback de grau N recupera até N−1 pacotes anteriores": o relato não é claro sobre a formulação. Pelos diapositivos, juntar os blocos n−1 e n−2 permite esconder perdas de até 2 pacotes consecutivos {{INF}}. Lê a definição exata de "grau" no enunciado.

### B2.5 Skype {{I}}

- Protocolo **proprietário** e cifrado, com uma **arquitetura P2P hierárquica** [S3, p. 36–38]:
    - **clientes**;
    - **supernós (SN)**, que formam uma overlay e fazem o mapeamento nome → IP;
    - um **servidor de login**.
- **Travessia de NAT**: quando os dois peers estão atrás de NAT, um SN (ou um peer como *relay*) faz de intermediário.
- V/F [T1], "as entidades do Skype são supernós e clientes": **incompleto**, porque falta o servidor de login. A resposta depende de a frase dizer "apenas". {{INF}}

## B3. Protocolos de tempo real e sinalização {{E}}

### B3.1 RTP

!!! def "RTP (RFC 3550) [S4, p. 26–31; S3, p. 42–46]"
    Define uma **estrutura de pacote** para dados de áudio e vídeo. Fornece:

    - **tipo de payload**;
    - **número de sequência**;
    - **timestamp**;
    - **identificador de fonte**.

    Corre normalmente **sobre UDP** (e também DCCP); **não** corre diretamente sobre IP. Os routers não veem o RTP: só os sistemas terminais o interpretam.

| Campo | Tamanho | Para que serve |
|---|---|---|
| Payload type | 7 bits | Codificação usada. Exemplos: 0 PCMµ, 3 GSM, 7 LPC, 26 Motion JPEG, 31 H.261, 33 MPEG-2 [S3, p. 45] |
| Sequence number | 16 bits | +1 por pacote; permite **detetar perdas** e reordenar |
| Timestamp | 32 bits | **Instante de amostragem do 1.º byte** do pacote. Exemplo: áudio a 8 kHz em blocos de 20 ms dá +160 por pacote |
| SSRC | 32 bits | Identifica a fonte (o stream) na sessão |
| CSRC | 0–15 × 32 bits | Fontes que contribuem, quando um **mixer** junta streams [S4, p. 36] |

- Cabeçalho fixo de **12 bytes** [S4].
- Um frame de vídeo partido em vários pacotes tem **o mesmo timestamp** em todos eles [S4].
- **Sessão RTP = canal de dados (RTP) + canal de controlo (RTCP)**. O RTCP usa a porta **RTP + 1** [S4, p. 28].
- Com vários media, "cada um é transmitido numa **sessão separada** ou **misturado numa só sessão**, consoante os codecs (ex.: MPEG mistura áudio e vídeo)" [S4, p. 28].
- O RTP **não** dá garantias de QoS nem de entrega a tempo [S4, p. 29].
- Porquê "tempo real"? Porque fornece o que é preciso para **reconstruir a temporização**, detetar perdas e identificar o conteúdo [S4, p. 30]. Isto responde à AA4, alínea 1b.

!!! warn "V/F do relato [T1]"
    - "O timestamp RTP relaciona-se com o instante em que o pacote é *enviado*": **falso**. Relaciona-se com o **instante de amostragem** (ou de captura) do conteúdo.
    - "Uma desvantagem do RTP é que cada stream multimédia exige uma sessão RTP": **falso como 'desvantagem obrigatória'**. Os diapositivos dizem que os media podem ir em sessões separadas **ou** misturados numa só [S4, p. 28]. {{INF}}
    - "RTP/SIP funcionam diretamente sobre IP": **falso** nos dois casos. O RTP corre sobre UDP; o SIP corre sobre UDP, TCP ou TLS, na porta 5060.

### B3.2 RTCP

- Pacotes de controlo enviados periodicamente por **todos os participantes** [S3, p. 47–50]. Tipos de relatório:
    - **SR** (*Sender Report*): timestamp NTP/RTP e contagens de pacotes e de bytes, que permitem a **sincronização** entre media (*lip-sync*);
    - **RR** (*Receiver Report*): fração perdida, pacotes perdidos, número de sequência mais alto e **jitter**;
    - **SDES**: descrição da fonte (CNAME, e-mail…);
    - **BYE** e **APP**.
- **Para que serve**: feedback de QoS (permite ao emissor adaptar a taxa), sincronização e identificação dos participantes.
- **Escala da largura de banda** [S3, p. 51]: o RTCP limita-se a **5 %** da largura de banda da sessão; **75 %** desse valor vai para os recetores e **25 %** para o emissor.
    - Exemplo: com vídeo a 2 Mbps, o RTCP fica em 100 kbps. Com R recetores, cada recetor envia a **75/R kbps** e o emissor a 25 kbps.

!!! warn "V/F do relato [T1]"
    "Quantos mais clientes RTP, mais tráfego RTCP gera cada um": **falso**. O total fica limitado a 5 %, por isso **cada participante envia *menos*** à medida que o número de participantes cresce (75/R).

### B3.3 SIP

!!! def "SIP (RFC 3261) [S4, p. 1–23; S3, p. 52–60]"
    Protocolo de **sinalização** da camada de aplicação para **criar, modificar e terminar sessões** com um ou mais participantes. É textual, parecido com o HTTP (pedidos e respostas), e usa a porta **5060**.

    Funções:

    1. **localização** do utilizador;
    2. **disponibilidade**;
    3. **capacidades** (media e codecs, negociados em **SDP**);
    4. **estabelecimento** da sessão;
    5. **gestão** da sessão (transferir, colocar em espera, alterar parâmetros).

| Entidade | Papel |
|---|---|
| **User Agent** | **UAC** (inicia pedidos) e **UAS** (responde); um UA tem os dois papéis |
| **Proxy** | Encaminha pedidos em nome do UA, de forma **recursiva** (o pedido segue por ele) |
| **Redirect server** | Devolve uma resposta 3xx com o novo endereço, de forma **iterativa** (o UA volta a tentar) |
| **Registrar** | Recebe os `REGISTER` e atualiza o **serviço de localização** |
| **Location service** | Base de dados que associa o URI SIP aos contactos atuais |

- **Métodos**: `REGISTER`, `INVITE`, `ACK`, `CANCEL`, `BYE`, `OPTIONS` [S4].
- **Respostas**:
    - 1xx provisória (100 Trying, 180 Ringing);
    - 2xx sucesso (200 OK);
    - 3xx redireção;
    - 4xx erro do cliente;
    - 5xx erro do servidor;
    - 6xx falha global (ex.: 606 Not Acceptable) [S4, p. 13].
- **Estabelecimento**: `INVITE` → (100/180) → `200 OK` → `ACK`, em *three-way*. Depois os media seguem **diretamente** entre os UA por RTP [S3, p. 53–54].

<figure>
<svg width="680" height="230" viewBox="0 0 680 230" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial" font-size="12">
<rect x="20" y="150" width="120" height="44" rx="8" fill="#eef4ff" stroke="#1f5fbf"/><text x="45" y="177">UA Alice</text>
<rect x="540" y="150" width="120" height="44" rx="8" fill="#eef4ff" stroke="#1f5fbf"/><text x="572" y="177">UA Bob</text>
<rect x="150" y="30" width="150" height="44" rx="8" fill="#f4efff" stroke="#6b3fb5"/><text x="162" y="57">Proxy domínio A</text>
<rect x="380" y="30" width="150" height="44" rx="8" fill="#f4efff" stroke="#6b3fb5"/><text x="392" y="57">Proxy domínio B</text>
<rect x="395" y="100" width="120" height="30" rx="6" fill="#fff9e0" stroke="#8a6d00"/><text x="405" y="120">Registrar/Location</text>
<line x1="90" y1="150" x2="200" y2="74" stroke="#6b3fb5" stroke-width="2"/><text x="95" y="105">1 INVITE</text>
<line x1="300" y1="52" x2="380" y2="52" stroke="#6b3fb5" stroke-width="2"/><text x="300" y="45">2 INVITE (DNS)</text>
<line x1="480" y1="74" x2="590" y2="150" stroke="#6b3fb5" stroke-width="2"/><text x="545" y="105">3 INVITE</text>
<line x1="455" y1="74" x2="455" y2="100" stroke="#8a6d00" stroke-dasharray="4"/>
<line x1="140" y1="185" x2="540" y2="185" stroke="#1d7a46" stroke-width="3"/><text x="230" y="205" fill="#1d7a46">Media RTP/RTCP diretos (depois de 200 OK / ACK)</text>
</svg>
<figcaption>"Trapézio SIP" para domínios diferentes. No mesmo domínio há só um proxy, que consulta o location service. A resposta é proposta para a AA3 (SIP, Q3), com base em [S3, p. 56–59; S4]. Os detalhes de DNS são {{COMP}}.</figcaption>
</figure>

- **SIP vs H.323** [S3, p. 61]:
    - **H.323** é uma *suite* completa e vertical da ITU (sinalização, registo, controlo de admissão, transporte e codecs), complexa;
    - **SIP** é do IETF, um componente único, e trabalha com RTP mas não o obriga. Filosofia "KISS", semelhante ao HTTP.

## B4. Alternativas ao TCP/UDP: SCTP e QUIC {{E}}

### B4.1 Motivação (pergunta da AA4 e de desenvolvimento em [T1])

- O TCP entrega um **fluxo de bytes ordenado**. Uma perda bloqueia todos os dados seguintes, mesmo que não tenham relação com ela (**head-of-line blocking**) [S4, p. 48–49].
- O TCP também **não** tem:
    - fronteiras de mensagem;
    - multihoming;
    - proteção contra SYN flooding.
- E a ligação TCP + TLS custa vários RTT.
- O **SCTP** nasceu para transportar **sinalização telefónica sobre IP** (SIGTRAN) [S4, p. 47–50].
- O **QUIC** resolve os mesmos problemas para a Web: elimina o HOL blocking, multiplexa streams, aumenta a segurança e acelera o estabelecimento [S4, p. 69].

### B4.2 SCTP (RFC 4960)

| Característica | Explicação [S4] |
|---|---|
| **Associação** | É o nome da "ligação" SCTP, entre dois *endpoints* que podem ter vários IP cada |
| **Orientado a mensagens** | Preserva as fronteiras das mensagens (*framing*) |
| **Multistreaming** | Até ~64k *streams* independentes numa associação; uma perda só bloqueia o seu stream (**sem HOL entre streams**) |
| **Multihoming** | Vários IP por endpoint. Um é o **caminho primário**; os outros servem de **redundância** (*failover*), com *heartbeats*. **Não** serve para balanceamento de carga |
| **Handshake de 4 vias** | `INIT` → `INIT-ACK` (com **cookie**) → `COOKIE-ECHO` → `COOKIE-ACK`. O servidor não guarda estado até receber o cookie de volta, o que **protege contra SYN flooding** [S4, p. 57–60] |
| Entrega ordenada **ou** não ordenada | Por mensagem |
| SACK obrigatório | ACKs seletivos |
| Chunks | O pacote tem um cabeçalho comum e vários *chunks* (DATA, INIT, SACK, HEARTBEAT…) |

**Comparação SCTP / TCP / UDP** [S4, p. 66]. Esta é a pergunta 2 da AA4.

| Serviço | SCTP | TCP | UDP |
|---|---|---|---|
| Transferência fiável | sim | sim | não |
| Entrega não ordenada | sim | não | sim |
| ACK seletivos | sim | opcional | não |
| Preserva fronteiras de mensagem | sim | não | sim |
| Multistreaming | sim | não | não |
| Multihoming | sim | não | não |
| Proteção contra SYN flooding | sim | não | n/a |
| Orientado à ligação | sim | sim | não |
| Controlo de congestionamento | sim | sim | não |
| Half-closed | não | sim | n/a |

!!! conf "Tabela mal extraída"
    No PDF [S4, p. 66] o texto da tabela sai **desalinhado**, por exemplo "Connection-oriented yes yes yes" e "Unordered data delivery yes no no". A tabela acima segue a comparação habitual da literatura do SCTP {{COMP}}, que é coerente com o resto dos diapositivos. **Confirma visualmente o diapositivo original** antes do exame.

**Exemplos de aplicações**:

- **SCTP**: sinalização telefónica (SIGTRAN, Diameter), WebRTC *data channels* (SCTP sobre DTLS) {{COMP}};
- **TCP**: Web, e-mail, transferência de ficheiros;
- **UDP**: DNS, VoIP/RTP, jogos.

### B4.3 QUIC (RFC 9000) e HTTP/3 (RFC 9114)

- Corre **sobre UDP**, em espaço de utilizador, e foi proposto pela Google em 2012 [S4, p. 69].
- **TLS 1.3 integrado** no handshake: combina numa só troca a negociação criptográfica e a de transporte [S4, p. 74].
- **Streams** independentes, bidirecionais ou unidirecionais: uma perda só afeta o seu stream, **sem HOL blocking** entre streams.
- **Migração de ligação**: a ligação é identificada por um *Connection ID* e não pelo tuplo IP/porta, por isso sobrevive a uma mudança de rede (Wi-Fi → 4G) [S4, p. 73, 75].
- Controlo de fluxo por créditos, por stream e por ligação [S4].

**Tempo até poder enviar dados, numa ligação nova** (AA4, Q3) {{COMP}}:

| Pilha | Handshake | RTT antes dos dados da aplicação |
|---|---|---|
| TCP | SYN, SYN-ACK, ACK | **1 RTT** |
| TCP + TLS 1.2 | TCP (1) + TLS (2) | **3 RTT** |
| TCP + TLS 1.3 | TCP (1) + TLS (1) | **2 RTT** |
| QUIC (nova) | Transporte e cripto juntos | **1 RTT** |
| QUIC (retoma) | Com chave anterior | **0 RTT** |

**HTTP/1.1 vs HTTP/2 vs HTTP/3** (AA4, Q4) {{COMP}}, articulado com [S4, p. 72]:

| | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---|---|---|---|
| Transporte | TCP (várias ligações em paralelo) | TCP (1 ligação) | **QUIC sobre UDP** |
| Multiplexagem | Não (pipelining pouco usado) | Streams binários sobre 1 TCP | Streams QUIC independentes |
| HOL blocking | Ao nível do HTTP e do TCP | **Persiste no TCP** | Eliminado entre streams |
| Segurança | TLS opcional | TLS na prática obrigatório nos browsers | **TLS 1.3 obrigatório e integrado** |
| Cabeçalhos | Texto | HPACK (comprimidos) | QPACK |
| Desvantagens | Muitas ligações; latência | Uma perda TCP bloqueia tudo | UDP bloqueado ou limitado por alguns firewalls; mais CPU; ferramentas menos maduras |

## B5. Comunicação em grupo: multicast IP {{E}}

### B5.1 Porquê multicast e o modelo de serviço

- **Motivação**: com unicast, a fonte envia N cópias; com broadcast, envia para todos. O multicast envia **uma cópia por ligação** apenas para quem tem interesse [S2, p. 2–4].
- **Endereço de grupo** de classe D (224.0.0.0/4). A fonte não precisa de conhecer os membros [S2].
- **ASM** (*Any-Source Multicast*): os recetores juntam-se a **(\*,G)** e recebem de qualquer fonte.
- **SSM** (*Source-Specific Multicast*): os recetores juntam-se a **(S,G)**. Exige IGMPv3 ou MLDv2 [S2, p. 9, 16].

### B5.2 IGMP / MLD (host ↔ router de acesso) [S2, p. 5–8, 24] {{E}}

| Versão | Novidades |
|---|---|
| **IGMPv1** | `Membership Query`, periódico e do router; `Membership Report` do host. Saída por *timeout* |
| **IGMPv2** | `Leave Group` explícito; **group-specific query**; eleição do **querier** (o router de IP mais baixo) |
| **IGMPv3** | **Filtragem por fonte** (INCLUDE/EXCLUDE), base do SSM |
| **MLD** | O equivalente para IPv6: MLDv1 ≈ IGMPv2; MLDv2 ≈ IGMPv3 |

- **Supressão de reports**: os hosts esperam um tempo **aleatório** antes de responder a um Query. Se outro host do mesmo grupo responder primeiro, não enviam [S2, p. 6–7].
- O IGMP funciona **só na LAN**. Entre routers, o encaminhamento multicast é feito pelo **PIM** (ou DVMRP / MOSPF) [S2, p. 11].

### B5.3 Árvores de distribuição {{E}}

<figure>
<svg width="700" height="250" viewBox="0 0 700 250" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial" font-size="12">
<text x="20" y="20" font-weight="bold" fill="#1f5fbf">(a) Árvore por fonte — (S,G) · SPT</text>
<circle cx="60" cy="60" r="16" fill="#1f5fbf"/><text x="54" y="64" fill="#fff">S1</text>
<circle cx="160" cy="60" r="16" fill="#1f5fbf"/><text x="154" y="64" fill="#fff">S2</text>
<circle cx="60" cy="130" r="14" fill="#fff" stroke="#333"/><text x="54" y="134">R1</text>
<circle cx="160" cy="130" r="14" fill="#fff" stroke="#333"/><text x="154" y="134">R2</text>
<circle cx="110" cy="200" r="14" fill="#fff" stroke="#333"/><text x="104" y="204">R3</text>
<rect x="250" y="190" width="40" height="22" fill="#ecf8f1" stroke="#1d7a46"/><text x="256" y="205">Rcv</text>
<line x1="60" y1="76" x2="60" y2="116" stroke="#1f5fbf" stroke-width="3"/>
<line x1="60" y1="144" x2="104" y2="188" stroke="#1f5fbf" stroke-width="3"/>
<line x1="160" y1="76" x2="160" y2="116" stroke="#b5470b" stroke-width="3"/>
<line x1="160" y1="144" x2="116" y2="188" stroke="#b5470b" stroke-width="3"/>
<line x1="124" y1="200" x2="250" y2="200" stroke="#555" stroke-width="3"/>
<text x="20" y="240">Uma árvore por fonte · caminhos ótimos · mais estado nos routers</text>
<text x="370" y="20" font-weight="bold" fill="#6b3fb5">(b) Árvore partilhada — (*,G) · RPT, com raiz no RP</text>
<circle cx="400" cy="60" r="16" fill="#1f5fbf"/><text x="394" y="64" fill="#fff">S1</text>
<circle cx="640" cy="60" r="16" fill="#1f5fbf"/><text x="634" y="64" fill="#fff">S2</text>
<circle cx="520" cy="90" r="18" fill="#6b3fb5"/><text x="511" y="94" fill="#fff">RP</text>
<circle cx="470" cy="170" r="14" fill="#fff" stroke="#333"/><text x="464" y="174">R4</text>
<circle cx="580" cy="170" r="14" fill="#fff" stroke="#333"/><text x="574" y="174">R5</text>
<rect x="450" y="205" width="40" height="22" fill="#ecf8f1" stroke="#1d7a46"/><text x="456" y="220">Rcv</text>
<rect x="560" y="205" width="40" height="22" fill="#ecf8f1" stroke="#1d7a46"/><text x="566" y="220">Rcv</text>
<line x1="414" y1="66" x2="502" y2="86" stroke="#1f5fbf" stroke-width="2" stroke-dasharray="6 3"/>
<line x1="626" y1="66" x2="538" y2="86" stroke="#1f5fbf" stroke-width="2" stroke-dasharray="6 3"/>
<line x1="512" y1="106" x2="476" y2="157" stroke="#6b3fb5" stroke-width="3"/>
<line x1="528" y1="106" x2="574" y2="157" stroke="#6b3fb5" stroke-width="3"/>
<line x1="470" y1="184" x2="470" y2="205" stroke="#6b3fb5" stroke-width="3"/>
<line x1="580" y1="184" x2="580" y2="205" stroke="#6b3fb5" stroke-width="3"/>
<text x="370" y="245">Fontes → RP em unicast (Register/encapsulamento) · RP → recetores pela RPT</text>
</svg>
<figcaption>As árvores por fonte (S,G) e partilhadas (*,G) estão descritas em [S2, p. 10–20]. Desenho meu.</figcaption>
</figure>

| | Árvore por fonte (S,G) | Árvore partilhada (*,G) |
|---|---|---|
| Raiz | A **fonte**, ou o router adjacente a ela | O **RP** (*rendezvous point*) ou core |
| Estado nos routers | Por fonte e por grupo: **muito** | Por grupo: **pouco** |
| Caminhos | Os **mais curtos** (menor atraso) | Podem ser **ineficientes** (passam pelo RP) |
| Bom para | Poucas fontes, fontes de alto débito | **Muitas fontes**, baixo débito [S2, p. 19] |
| Exige | — | Mecanismo de escolha do RP; encaminhar as fontes até ao RP (encapsulamento em PIM-SM) |

- **Opt-out** (*flood & prune*): por defeito todos recebem, e quem não quer envia **Prune**. Exemplos: PIM-DM, DVMRP [S2, p. 10–14].
- **Opt-in** (*explicit join*): só recebe quem envia **Join**. Exemplos: PIM-SM, CBT, MOSPF (este com *membership* via LSA) [S2, p. 10–13].

!!! def "RPF: Reverse Path Forwarding [S2, p. 21]"
    O router determina a **interface upstream**, isto é, a que usaria para enviar unicast **para a fonte** (ou para o RP). Essa interface serve para duas coisas:

    - é a **saída** das mensagens de controlo (Join, Prune, Graft);
    - é a **única entrada aceite** para dados multicast. Um pacote que chegue por outra interface é **descartado**, o que evita duplicados e ciclos.

    O PIM faz a consulta RPF na **MRIB** (*Multicast Routing Information Base*), semelhante a uma tabela unicast. Por isso o PIM é "*Protocol Independent*": usa a tabela de qualquer protocolo unicast.

### B5.4 PIM-DM (Dense Mode) [S2, p. 26–28] {{E}}

1. A fonte começa a enviar. Os dados são **inundados** (*flood*) para toda a rede, com verificação **RPF** em cada router.
2. Um router sem recetores interessados (nem routers a jusante que queiram) envia **Prune (S,G)** upstream, e o upstream deixa de enviar por essa interface.
3. O estado de prune **expira** (*time-out*). Os dados voltam a inundar a zona podada, e ela volta a podar ou aceita, se houver interesse.
4. Se aparecer um recetor numa zona podada, o router envia **Graft (S,G)** upstream. O Graft é **confirmado por um ACK explícito**, o único caso de confirmação explícita no PIM.

- **Vantagens**:
    - eficiente quando os recetores são **densos**;
    - não precisa de configurar um RP.
- **Desvantagens**:
    - **estado (S,G) em todos os routers**, para todas as fontes;
    - não escala quando há poucos interessados.

### B5.5 PIM-SM (Sparse Mode) [S2, p. 23–25] {{E}}

1. Os hosts anunciam interesse por **IGMP/MLD**. Na LAN é eleito um **DR** (*Designated Router*).
2. O DR envia **Join (\*,G)** hop-by-hop em direção ao **RP**. Os routers do caminho criam estado, e assim forma-se a **RPT** (*RP Tree*, a árvore partilhada).
3. O DR da fonte **encapsula** os dados em mensagens *Register*, enviadas por **unicast ao RP**. O RP desencapsula e envia pela RPT. {{COMP}}: este passo é descrito em [S2, p. 19] e o nome *Register* é da RFC 7761.
4. **Otimizações** {{COMP}}, porque os diapositivos 25–26 não têm texto extraível:
    - o RP pode enviar Join (S,G) em direção à fonte, para receber **sem encapsulamento**, e depois envia *Register-Stop*;
    - os DR dos recetores podem mudar para a **SPT** com Join (S,G) e podar a fonte da RPT.
5. É um protocolo de **soft state**: os Joins são **reenviados periodicamente** e o estado expira se não forem refrescados [S2, p. 23].

- **Vantagens** [S2, p. 25]:
    - independente do protocolo unicast;
    - **escala bem**;
    - suporta ASM e **SSM**;
    - árvores partilhadas, sem estado por fonte, **e** árvores por fonte, com caminhos eficientes.
- **Desvantagens**:
    - nas árvores partilhadas é preciso **encapsular e desencapsular** entre a fonte e o RP;
    - é preciso um mecanismo fonte → RP e a configuração do RP.

!!! warn "Pergunta da AA2 (Q3): o PIM-SM usa uma rede *overlay*?"
    **Não.** O PIM-SM é encaminhamento multicast **ao nível de rede**: o estado está nos routers e a árvore é construída por Joins hop-by-hop. O que existe é **encapsulamento em túnel unicast** (Register) entre o DR da fonte e o RP, que *não* é uma overlay aplicacional. A afirmação "usa árvore partilhada" é verdadeira; "usa uma overlay" é falsa. Resposta proposta {{INF}}, coerente com [S2, p. 19, 23–24].

!!! key "Quando usar cada modo (AA2, Q2)"
    - **PIM-DM**: domínio **pequeno e denso**, onde quase todas as sub-redes querem o tráfego. Exemplos: LAN de um campus com IPTV para todos, ou uma sala de *trading*.
    - **PIM-SM**: recetores **esparsos e dispersos**, e domínios grandes ou WAN. Exemplos: webinars na Internet, distribuição de conteúdos por ISP, IPTV de operador com SSM.
    - Os exemplos são {{COMP}}; o critério (densidade) é [S2, p. 26–28].

# C. Trabalhos práticos e exercícios: metodologia

!!! obj "Objetivos"
    Ligar os TPs à teoria e ter um **método passo a passo** para as perguntas de cálculo e de esquema.

## C1. Ligação dos TPs à teoria

| TP | O que fizeste ou terás feito | Teoria que treina |
|---|---|---|
| **TP1** [TP1] | Emulação em **CORE**, captura em **Wireshark**, **FFmpeg**: streaming HTTP simples, **MPEG-DASH**, **HTTP/3/QUIC**, **RTP/RTCP** em unicast e multicast (com SAP), com perfis de rede diferentes | B2.3 (buffering, DASH), B3.1–B3.2 (RTP/RTCP, jitter, perdas), B4.3 (QUIC), B5 (multicast) |
| **TP2** [TP2] | Serviço de streaming **OTT** numa **rede overlay** sobre uma underlay: bootstrap, construção da overlay, encaminhamento, monitorização e recuperação | B1.1 (P2P/overlay), B5.3 (árvores de distribuição a nível aplicacional), B2.3 |

!!! ex "Dados reais que tens na pasta"
    O ficheiro `ESR_CSV Casting.odt` tem estatísticas de streams RTP (perdas e jitter) de testes do TP1. Servem para ilustrar as fórmulas do RTCP RR (perdas e jitter). Não os reproduzi aqui.

!!! conf "Ficheiros fora de sítio na pasta ESR"
    `TP1/TP2_Redes_Fixas_figuras_boas.pdf` é um relatório de **RFM / MPLS** e não pertence a ESR. `do-spaces-latency-braga.pdf` é uma medição de RTT da DigitalOcean. Ignora os dois para o exame.

## C2. Método para as contas C/S vs P2P

!!! method "5 passos"
    1. **Converter unidades**: F em bits (1 kbit = 1024 bits, se o enunciado o disser) e os débitos em bit/s (1 kbps = 1000).
    2. Calcular os termos fixos: **F/u_s** e **F/d_min**.
    3. Calcular os termos que dependem de N: **N·F/u_s** (C/S) e **N·F/(u_s + N·u)** (P2P, com u_i iguais).
    4. Tirar o **máximo** de cada fórmula e **dizer qual o termo dominante** (é isso que os V/F testam).
    5. Concluir: C/S cresce de forma linear em N; P2P é sublinear e satura em F·N/(N·u) = F/u quando N·u ≫ u_s.

## C3. Método para a pergunta de esquemas de multicast

!!! method "Desenhar trocas de mensagens e árvores (pergunta tipo de [T1])"
    1. **Descobre o modo** pelas pistas do enunciado:
        - "os routers só reencaminham depois de pedido" ou "há um RP" → **opt-in / PIM-SM**;
        - "o tráfego chega a todos e quem não quer corta" → **opt-out / PIM-DM**.
    2. **Identifica o tipo de árvore e a notação**:
        - duas fontes para o mesmo grupo: árvores (S1,G) e (S2,G) **separadas** em DM ou SPT;
        - **uma** árvore (\*,G) com raiz no RP em SM.
    3. Para cada evento (C1 junta-se, C5 junta-se, C1 sai):
        - (a) **IGMP** Report ou Leave na LAN;
        - (b) a mensagem PIM do DR (Join, Graft ou Prune), com a **direção** (upstream, por RPF);
        - (c) que routers criam ou removem estado;
        - (d) a árvore final, com uma cor por fonte.
    4. **Cuidados que o relato menciona**:
        - a árvore começa no **router adjacente à fonte**; a ligação fonte–router é rede de acesso;
        - se já existe um ramo até ao router de um novo recetor, **não é preciso alterar a árvore**: o conteúdo já lá chega;
        - "o tempo até ao cliente é igual em qualquer árvore" é normalmente **falso**, porque a RPT passa pelo RP e o caminho pode ser mais longo.
    5. Leva **canetas de cores** (dica do relato [T1]).

# D. Análise de provas anteriores

!!! obj "Objetivos"
    Saber o que já saiu, com que formato, e o que é provável. A probabilidade fica marcada como inferência.

## D1. Fontes de evidência

| Fonte | Natureza | Fiabilidade |
|---|---|---|
| [T1] `Teste/Teste redes.pdf` | Relato **de memória** de um aluno: "não me lembro bem das perguntas" | Baixa a média. Ano não indicado |
| AA1–AA4 (22/23 e 25/26) | Fichas oficiais de autoavaliação do docente | Alta quanto à matéria; **não** são exames |
| [T2] `Teste/image.png` | Uma pergunta de quiz do Kurose | Baixa relevância |
| R1, R2 | Resumos de terceiros (2024 e 2022) | Secundários: úteis para rever, mas não são autoridade |

## D2. Estrutura da prova segundo o relato [T1] {{PAD}}

| Parte | Formato | Temas mencionados |
|---|---|---|
| 1 | **V/F**, em que cada resposta errada desconta **meia certa** | Portas TCP/UDP; Skype; tracker do BitTorrent; enter deep; UAC/UAS do SIP; FEC piggyback; interleaving; timestamp RTP; sessão RTP por stream; tráfego RTCP por cliente; RTP/SIP sobre IP; SCTP multihoming/multistreaming |
| 2 | **Esquemas de multicast**: identificar opt-in/opt-out, duas fontes, 3 alíneas (C1 junta-se, C5 junta-se, C1 sai), mais V/F sobre atrasos e árvores | B5 inteiro |
| 3 | **Contas C/S vs P2P** em V/F ("no mínimo X s"; "o upload dos clientes afeta o tempo em C/S"; "P2P é sempre menor") | B1.4 |
| 4 | **Desenvolvimento**, uma de duas: DASH vs HTTP simples; motivação do QUIC e do SCTP | B2.3, B1.6, B4.1 |

## D3. Correspondência entre temas e fichas oficiais {{EXP}}

| Tema | AA (25/26) | No relato [T1]? | Prioridade |
|---|---|---|---|
| C/S vs P2P, requisitos, distribuição de ficheiros | AA1 Q1–Q3 | Sim (parte 3) | {{E}} |
| Árvores por fonte e partilhadas, PIM-SM vs PIM-DM, overlay? | AA2 Q1–Q3 | Sim (parte 2) | {{E}} |
| Débitos de áudio/vídeo, redundância, PCM, 3 categorias | AA3 (Áudio/Vídeo) | Indireto | {{I}} |
| HTTP streaming / DASH, UDP, buffering | AA3 (Streaming) | Sim (parte 4) | {{E}} |
| VoIP: qualidade, recuperação de perdas | AA3 (VoIP) | Sim (V/F FEC) | {{I}} |
| SIP: objetivos, entidades, mesmo domínio vs domínios diferentes | AA3 (SIP) | Sim (V/F UAC/UAS) | {{E}} |
| RTP/RTCP | AA4 Q1 | Sim (vários V/F) | {{E}} |
| SCTP/QUIC: motivação e características | AA4 (Novas opções) Q1 | Sim (parte 4) | {{E}} |
| SCTP vs TCP vs UDP; tempos de handshake; HTTP/1.1, 2, 3 | AA4 Q2–Q4 (**novas em 25/26**) | Não | {{I}} |

!!! inf "O que é provável (hipóteses, não certezas)"
    - As AA de 25/26 acrescentam perguntas que não estavam nas de 22/23: AA2 Q3 (overlay), AA4 Q2–Q4 (comparação SCTP/TCP/UDP, handshakes, HTTP/1.1/2/3). Isso sugere que o docente atual dá **mais peso a QUIC/HTTP/3 e a comparações de transporte** {{INF}}.
    - A estrutura "V/F + esquema de multicast + contas + desenvolvimento" vem de **um único teste** recordado. Pode ter mudado com o novo docente (o programa e os diapositivos 26/27 são do Prof. Flávio Silva) {{INF}}.
    - O que é **muito provável**, por ser coerente em todas as fontes: contas de distribuição, multicast (árvores e PIM), RTP/RTCP, SIP e SCTP/QUIC {{INF}}.

## D4. Armadilhas recorrentes {{PAD}}

| Afirmação típica | Resposta | Porquê |
|---|---|---|
| TCP e UDP não podem usar o mesmo número de porta | Falso | Espaços de portas independentes |
| O tracker é o conjunto de peers | Falso | Isso é o *torrent* |
| O timestamp RTP é o instante de envio | Falso | É o instante de amostragem |
| Mais participantes → mais RTCP por participante | Falso | O total está limitado a 5 % (75/R) |
| RTP ou SIP correm diretamente sobre IP | Falso | Ambos sobre UDP (o SIP também sobre TCP) |
| Interleaving acrescenta bits redundantes | Falso | Sem redundância; acrescenta latência |
| O multihoming do SCTP faz balanceamento de carga | Falso | Serve de redundância, com caminho primário |
| Em C/S o upload dos clientes reduz o tempo | Falso | Só u_s e d_min contam |
| P2P é sempre estritamente mais rápido | Falso | Para N pequeno o limite pode ser igual |
| O PIM-SM usa uma overlay | Falso | É nível de rede; há só túnel de Register até ao RP |
| No PIM-DM nada é confirmado | Falso | O Graft tem ACK explícito |

# E. Preparação ativa

!!! obj "Como usar"
    Responde **por escrito e sem ver nada**. Só depois abres as soluções em E3 e E4. As perguntas marcadas "[AA]" ou "[T1]" vêm das fontes. As marcadas "**[treino]**" foram **criadas para este dossier** a partir dos diapositivos e **não** são de provas reais.

## E1. Exercícios das fichas (com cálculo)

!!! exer "E1.1 · AA1 Q3 (25/26)"
    - Ficheiro F = 4 Gbits; u_s = 2 Gbps; d_i = 200 Mbps.
    - Calcula o tempo mínimo de distribuição para N = 10, 100 e 1000 e para u_i = 2, 10 e 20 Mbps, em **C/S** e **P2P**.
    - Apresenta uma tabela e tira conclusões. (1 kbit = 1024 bits; 1 kbps = 1000 bit/s.)

!!! exer "E1.2 · AA3 Áudio/Vídeo Q1"
    - O Monstro vê vídeo a 4 Mbps e a Bela ouve áudio a 200 kbps, ambos durante 1 h.
    - Compara o volume (em MB) e a sensibilidade a atrasos e perdas.

!!! exer "E1.3 · AA3 Áudio/Vídeo Q3"
    Amostragem a 16 000 amostras/s com 1024 níveis. Qual é o débito PCM?

!!! exer "E1.4 · AA3 Streaming Q3"
    Servidor a 2 Mbps; a reprodução começa aos 8 Mbits. Qual é o atraso inicial?

!!! exer "E1.5 · RTCP [treino]"
    - Sessão com um emissor de vídeo a 4 Mbps e 50 recetores.
    - Quanto pode enviar de RTCP o emissor? E cada recetor?

!!! exer "E1.6 · Áudio em RTP [treino]"
    - Áudio a 8 kHz, PCM de 8 bits, pacotes de 20 ms.
    - Quantos bytes de payload tem cada pacote? Quanto aumenta o timestamp por pacote?
    - Qual é o débito com os cabeçalhos RTP (12 B), UDP (8 B) e IPv4 (20 B)?

## E2. Verdadeiro/Falso (estilo do relato [T1])

!!! exer "E2.1 · Responde V ou F e justifica numa linha"
    1. Dois processos no mesmo host podem usar a porta 5000, um em TCP e outro em UDP. [T1]
    2. No BitTorrent, chama-se *tracker* ao conjunto de peers que trocam um ficheiro. [T1]
    3. Na distribuição C/S, aumentar o upload dos clientes reduz o tempo mínimo de distribuição. [T1]
    4. Na distribuição P2P, o tempo mínimo é sempre estritamente menor que em C/S. [T1]
    5. O timestamp RTP indica o instante em que o pacote foi enviado. [T1]
    6. Quantos mais recetores houver numa sessão RTP, mais tráfego RTCP gera cada recetor. [T1]
    7. O SIP corre diretamente sobre IP. [T1]
    8. O interleaving não acrescenta redundância, mas aumenta a latência. [T1]
    9. O multihoming do SCTP permite distribuir o tráfego por vários caminhos em simultâneo (balanceamento). [T1]
    10. No PIM-DM, as mensagens de Graft são confirmadas explicitamente. **[treino]**
    11. Uma árvore partilhada exige menos estado nos routers do que árvores por fonte. **[treino]**
    12. O handshake do SCTP usa um cookie para proteger contra SYN flooding. **[treino]**
    13. No DASH, é o servidor que decide a taxa de codificação de cada chunk. **[treino]**
    14. Um *redirect server* SIP reencaminha o INVITE até ao destino. **[treino]**
    15. O IGMPv3 permite ao host indicar de que fontes quer receber. **[treino]**
    16. O QUIC elimina o HOL blocking entre streams porque corre sobre UDP e gere os streams de forma independente. **[treino]**

## E3. Perguntas de desenvolvimento (das fichas)

!!! exer "E3.1 · AA2 Q1"
    Diferença entre árvores por fonte e partilhadas: entidades, construção, vantagens e desvantagens.

!!! exer "E3.2 · AA2 Q3"
    "O PIM-SM geralmente utiliza uma árvore partilhada e para isso utiliza uma rede overlay." É verdade?

!!! exer "E3.3 · AA3 Streaming Q1"
    Duas soluções de streaming sobre HTTP e a sua comparação de desempenho.

!!! exer "E3.4 · AA3 SIP Q3"
    Ilustra o estabelecimento de uma sessão SIP (i) no mesmo domínio e (ii) em domínios diferentes.

!!! exer "E3.5 · AA4 Q1a/b (Novas opções)"
    Motivação do SCTP e do QUIC; características do SCTP e aplicações que beneficiam dele.

!!! exer "E3.6 · Esquema de multicast **[treino, no formato do relato T1]**"
    - **Topologia**: a fonte S liga-se a R1; R1–R2, R1–R3, R2–R4, R3–R4, R4–R5. Os clientes C1 estão em R2 e C5 em R5. O RP é R4 (se aplicável).
    - **Enunciado**: "os routers só encaminham tráfego multicast para interfaces onde foi recebido um pedido explícito".
    - Pede-se:
        - (a) que modo é este? Que notação de árvore?
        - (b) mensagens e árvore quando C1 se junta;
        - (c) quando C5 se junta;
        - (d) quando C1 sai.

## E4. Soluções (só depois de tentares)

<details class="sol" markdown="1"><summary>Solução E1.1 (AA1 Q3)</summary>

F = 4 × 1024³ = 4 294 967 296 bits. Termos fixos: F/u_s = 2,147 s; F/d_min = 21,47 s.

| N | C/S (qualquer u_i) | P2P u=2 Mbps | P2P u=10 Mbps | P2P u=20 Mbps |
|---|---|---|---|---|
| 10 | **21,47 s** (N·F/u_s = 21,47 = F/d) | 21,47 s (domina F/d; N·F/(u_s+Nu) = 21,26) | 21,47 s (20,45) | 21,47 s (19,52) |
| 100 | **214,75 s** | **195,23 s** | **143,17 s** | **107,37 s** |
| 1000 | **2147,48 s** | **1073,74 s** | **357,91 s** | **195,23 s** |

Conclusões:

- C/S cresce **de forma linear** com N e não depende de u_i.
- P2P cresce muito menos e melhora com u_i.
- Para N = 10 os dois são iguais, porque domina o download do cliente (F/d_min).
- A versão 22/23 (u_s = 1 Gbps, d = 100 Mbps, u_i = 1/5/10 Mbps) dá **exatamente o dobro** de cada valor, porque todos os débitos são metade.

Valores calculados por mim; não há solução oficial.
</details>

<details class="sol" markdown="1"><summary>Solução E1.2 – E1.6</summary>

- **E1.2.**
    - Vídeo: 4 Mbps × 3600 s = 14 400 Mbit = **1800 MB**. Áudio: 200 kbps × 3600 = 720 Mbit = **90 MB**, ou seja 20× menos.
    - Se ambos forem *streaming* de conteúdo armazenado, toleram alguns segundos de atraso inicial, graças ao buffer, e alguma perda.
    - O vídeo comprimido é mais sensível a perdas, porque os erros se propagam por causa da redundância temporal. O áudio sofre mais com congelamentos percetíveis. Esta parte é {{COMP}}.
- **E1.3.** log₂1024 = 10 bits por amostra; 16 000 × 10 = **160 kbps**.
- **E1.4.** 8 Mbit ÷ 2 Mbps = **4 s**.
- **E1.5.** RTCP = 5 % × 4 Mbps = 200 kbps. O emissor fica com 25 % = **50 kbps**. Os recetores ficam com 75 % = 150 kbps, ou seja **3 kbps cada** (150/50). Regra de [S3, p. 51].
- **E1.6.**
    - 8000 × 0,02 = 160 amostras × 1 B = **160 B** de payload por pacote. O timestamp aumenta **+160** por pacote.
    - Pacote completo: 160 + 12 + 8 + 20 = 200 B. A 50 pacotes/s isso dá 200 × 8 × 50 = **80 kbps** (contra 64 kbps sem cabeçalhos).
</details>

<details class="sol" markdown="1"><summary>Solução E2.1 (V/F)</summary>

1. **V**: os espaços de portas TCP e UDP são independentes.
2. **F**: isso é o *torrent*; o tracker é o servidor que regista os peers [S1].
3. **F**: D_cs depende apenas de N·F/u_s e de F/d_min [S1, p. 22].
4. **F**: o limite pode ser igual, por exemplo quando F/d_min domina (N = 10 em E1.1).
5. **F**: é o instante de **amostragem** do 1.º byte [S3, p. 45].
6. **F**: cada recetor envia 75/R % do RTCP, menos quando há mais recetores [S3, p. 51].
7. **F**: o SIP corre sobre UDP, TCP ou TLS (porta 5060).
8. **V** [S3, p. 35].
9. **F**: o caminho primário é usado e os outros servem de **redundância** [S4].
10. **V**: é o único caso de ACK explícito no PIM [S2, p. 27].
11. **V**: o estado é (\*,G) por grupo, e não (S,G) por fonte [S2, p. 19].
12. **V**: `INIT-ACK` leva o cookie e o servidor só cria estado com `COOKIE-ECHO` [S4, p. 57–60].
13. **F**: é o **cliente** que escolhe, com base no manifest e na largura de banda medida [S1, p. 35–36].
14. **F**: isso faz o **proxy**; o redirect devolve 3xx com o novo contacto [S4].
15. **V**: filtragem INCLUDE/EXCLUDE de fontes, que é a base do SSM [S2, p. 8].
16. **V**: em parte. O mérito é dos **streams independentes** do QUIC, e o UDP é apenas o substrato (o UDP por si não tem streams). Numa resposta escrita, explica isto.
</details>

<details class="sol" markdown="1"><summary>Solução E3.1 – E3.5 (tópicos de resposta)</summary>

- **E3.1.**
    - **Por fonte (S,G)**: a raiz é a fonte, e cada fonte tem a sua árvore, construída por flood & prune (DM) ou por Join (S,G) em direção à fonte (SM/SSM). Caminhos mínimos e menor atraso, mas estado proporcional a fontes × grupos.
    - **Partilhada (\*,G)**: a raiz é o RP ou core. Os recetores fazem Join (\*,G) em direção ao RP, e as fontes enviam ao RP (encapsuladas). Menos estado e boa com muitas fontes, mas há caminhos subótimos, concentração de tráfego no RP e é preciso escolher o RP [S2, p. 10–20].
- **E3.2.** **Falso** quanto à overlay (ver B5.5).
- **E3.3.**
    - (1) **HTTP progressivo / não adaptativo**: um ficheiro a uma só taxa, pedido por HTTP GET (com byte-range).
    - (2) **DASH ou HLS**: chunks a várias taxas e um manifest; o cliente adapta a taxa.
    - Desempenho: o DASH adapta-se à largura de banda (menos congelamentos e melhor qualidade média), funciona com CDN e caches e não é bloqueado por firewalls. O HTTP simples desperdiça ou congela quando a largura de banda varia [S1, p. 35–36; S3, p. 20–22].
- **E3.4.**
    - **Mesmo domínio**: o UA de Alice envia INVITE ao proxy do domínio; o proxy consulta o location service (preenchido por REGISTER); o proxy reencaminha a Bob; seguem-se 180 e 200, e o ACK; os media vão diretos.
    - **Domínios diferentes**: proxy A → (DNS do domínio B) → proxy B → Bob. É o trapézio da figura em B3.3.
- **E3.5.** Ver B4.1 e B4.2:
    - HOL blocking, fluxo de bytes sem fronteiras, sem multihoming, SYN flood, latência do handshake TCP+TLS;
    - SCTP: multistreaming, multihoming, mensagens, cookie;
    - aplicações: SIGTRAN, Diameter, WebRTC data channels.
</details>

<details class="sol" markdown="1"><summary>Solução E3.6 (esquema de multicast [treino])</summary>

- **(a)** "Só após pedido explícito" significa **opt-in**, ou seja **PIM-SM**. Com RP em R4, a árvore por defeito é **partilhada (\*,G)**, com raiz em R4. S envia através de R1, que encapsula em Register até R4.
- **(b) C1 junta-se.**
    - C1 envia IGMP Report a R2 (o DR).
    - R2 envia Join (\*,G) por RPF em direção ao RP: R2 → R4.
    - Fica estado (\*,G) em R2 e R4.
    - Árvore: R4 → R2 → C1.
    - Os dados vão S → R1 → (Register, unicast) → R4 → R2 → C1.
- **(c) C5 junta-se.**
    - IGMP Report a R5; R5 envia Join (\*,G) para R4.
    - Acrescenta-se o ramo R4 → R5. O ramo R4 → R2 **não muda**.
- **(d) C1 sai.**
    - C1 envia IGMP Leave (v2); R2 faz um group-specific query.
    - Sem resposta, R2 envia Prune (\*,G) a R4 e remove o estado. A árvore fica R4 → R5.
- **Variante PIM-DM.** Se o enunciado dissesse "o tráfego é enviado para toda a rede e os routers sem interessados cortam", seria **opt-out**:
    - (S,G) com raiz junto à fonte (R1), com flood e Prunes;
    - um recetor novo numa zona podada provoca um Graft, com ACK.
- Este exercício foi **criado para treino**; a topologia **não** é a do teste real.
</details>

# F. Revisão rápida

## F1. Fórmulas e números (1 página)

| O quê | Fórmula / valor | Fonte |
|---|---|---|
| Distribuição C/S | D ≥ max{N·F/u_s, F/d_min} | S1 p. 22 |
| Distribuição P2P | D ≥ max{F/u_s, F/d_min, N·F/(u_s+Σu_i)} | S1 p. 23 |
| Unidades (AA1) | 1 kbit = 1024 bits; 1 kbps = 1000 bit/s | AA1 |
| PCM | débito = amostras/s × log₂(níveis) | S3 p. 3–4 |
| Telefone / CD | 64 kbps / 1,411 Mbps | S3 |
| Atraso de arranque | dados no buffer ÷ taxa de chegada | AA3 |
| VoIP | < 150 ms bom; > 400 ms mau; chunks de 20 ms = 160 B a 64 kbps | S3 p. 24–25 |
| Playout adaptativo | dᵢ=(1−α)dᵢ₋₁+α(rᵢ−tᵢ); vᵢ=(1−β)vᵢ₋₁+β\|rᵢ−tᵢ−dᵢ\|; pᵢ=tᵢ+dᵢ+K·vᵢ | S3 p. 30–32 |
| FEC XOR | +1/n de débito; recupera 1 perda em n+1 | S3 p. 33 |
| RTP | cabeçalho de 12 B; PT 7 b; seq 16 b; TS 32 b; SSRC 32 b; RTCP na porta RTP+1 | S3 p. 45; S4 p. 28 |
| RTCP | 5 % da sessão; 75 % recetores (75/R cada); 25 % emissor | S3 p. 51 |
| SIP | porta 5060; respostas 1xx–6xx | S4 |
| BitTorrent | chunks de 256 kb; top 4 a cada 10 s; unchoke otimista a cada 30 s | S1 p. 26–29 |
| Handshakes | TCP 1 RTT; +TLS1.2 = 3; +TLS1.3 = 2; QUIC 1 (0 na retoma) | {{COMP}} |

## F2. Comparações em tabela

| Par | A diferença numa frase |
|---|---|
| C/S vs P2P | Servidor central vs peers que servem e consomem (autoescalável) |
| TCP vs UDP | Fiável e com controlo de congestionamento vs mínimo e rápido |
| UDP streaming vs HTTP streaming | Taxa constante, sem firewall-friendliness vs TCP e caches, base do DASH |
| Enter deep vs bring home | Muitos clusters perto dos utilizadores vs poucos em IXPs |
| FEC vs interleaving | Redundância (débito) vs reordenação (latência) |
| Proxy vs redirect (SIP) | Recursivo vs iterativo (3xx) |
| SIP vs H.323 | Componente simples do IETF vs suite completa da ITU |
| RTP vs RTCP | Dados (PT, seq, TS, SSRC) vs controlo (SR, RR, SDES, BYE) |
| SCTP vs TCP | Mensagens, multistream, multihoming, cookie vs fluxo de bytes |
| QUIC vs TCP+TLS | 1 RTT (0 na retoma), streams sem HOL, migração vs 2–3 RTT |
| (S,G) vs (\*,G) | Por fonte, ótima, muito estado vs partilhada, RP, pouco estado |
| Opt-in vs opt-out | Join explícito (SM) vs flood & prune (DM) |
| PIM-SM vs PIM-DM | Esparsa, RP, soft state, escala vs densa, sem RP, estado em todos |
| IGMP v1 / v2 / v3 | Query+Report / + Leave e querier / + filtro de fontes (SSM) |

## F3. Lista de verificação antes do exame

- [ ] Consigo refazer a tabela de E1.1 em 10 minutos.
- [ ] Sei desenhar PIM-SM e PIM-DM para "junta-se / junta-se / sai".
- [ ] Sei os 4 campos principais do cabeçalho RTP e para que servem.
- [ ] Sei a regra dos 5 % do RTCP e porque o tráfego por participante desce.
- [ ] Sei explicar a motivação do SCTP e do QUIC em 5 linhas.
- [ ] Sei as entidades SIP e os passos INVITE / 200 / ACK.
- [ ] Levo canetas de cores.
