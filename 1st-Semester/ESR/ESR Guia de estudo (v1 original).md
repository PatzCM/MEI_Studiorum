# ESR – Guia de estudo para o teste (respostas prontas)

Dec 11, 2026

## O que sai no teste e como usar este guia

O que mais pesa no teste são o desenho de multicast e as contas de distribuição de ficheiros (C/S vs P2P); ambos têm método fixo e ficam mecânicos depois de treinados duas ou três vezes.

| Bloco do teste | O que costuma sair | Onde está aqui |
| --- | --- | --- |
| Contas C/S vs P2P + V/F | Tabela de tempos mínimos de distribuição; V/F sobre bottleneck, upload dos clientes, P2P vs C/S | Secção 2 |
| Multicast: desenho + V/F | Dois servidores para o mesmo grupo; 3 alíneas (C1 entra, C5 entra, C1 sai); mensagens trocadas + árvore final | Secção 3 |
| V/F de conceitos | Portas TCP/UDP, Skype, BitTorrent, FEC/piggyback/interleaving, RTP/RTCP, SIP, SCTP | Secção 4 |
| 2 perguntas de desenvolvimento | DASH vs HTTP simples; motivações do SCTP e do QUIC (mais as das fichas 1 a 4) | Secção 5 |

Nos V/F, uma resposta errada desconta meia certa. Responder compensa quando tens mais de 1/3 de confiança: o ganho esperado é p × 1 − (1 − p) × 0,5, que fica positivo a partir de p = 1/3.

Fontes usadas: os slides do projeto (capítulos 2 e 9, multicast, SIP/RTP/SCTP/QUIC), as quatro fichas de auto-avaliação, o resumo ResumosTesteV2, o relato do teste do ano passado e o dossiê ESR do teu repositório MEI\_Studiorum (análise de exames e revisão rápida). O relato do teste é de memória de um aluno, por isso dou sempre a regra geral além da resposta, para o caso de o enunciado real ser ligeiramente diferente.

O exame é na segunda-feira 14/12/2026, das 17:00 às 20:00. No teu repositório (1st-Semester/ESR) já existe um dossiê de estudo e uma análise de exames; este guia segue as mesmas conclusões (confirmei que os V/F e as contas batem certo) e acrescenta respostas escritas e o desenho passo a passo. A Ficha 1 que está no projeto é a versão 22/23; a versão 25/26 tem outros números e está resolvida na secção Cálculos. Treina as duas, porque os slides deste ano são do professor atual.

## Cálculos resolvidos

Todas as contas de distribuição de ficheiros saem de duas fórmulas; o truque é calcular cada termo e ver qual é o maior, porque esse termo é o gargalo.

### Fórmulas de distribuição de um ficheiro de F bits a N nós

```latex
D_{CS} = \max\left\{ \frac{N\,F}{u_s},\ \frac{F}{d_{min}} \right\}
```

```latex
D_{P2P} = \max\left\{ \frac{F}{u_s},\ \frac{F}{d_{min}},\ \frac{N\,F}{u_s + \sum_i u_i} \right\}
```

- **N·F/us** (só C/S): o servidor tem de enviar N cópias, uma a uma, pelo seu upload.
- **F/us** (só P2P): o servidor tem de enviar pelo menos uma cópia completa.
- **F/dmin**: o cliente com menor download tem de receber F bits; é um mínimo em ambos os modelos.
- **N·F/(us + Σui)** (só P2P): o conjunto tem de descarregar N·F bits e a capacidade total de upload é a do servidor mais a de todos os peers.

Método em 4 passos: (1) converter tudo para bits e bit/s; (2) calcular cada termo; (3) o tempo é o maior termo; (4) dizer quem é o gargalo (upload do servidor, download do cliente mais lento ou upload agregado).

### Ficha 1, questão 3, passo a passo

Unidades do enunciado: dados 1 kbit = 1024 bits, débitos 1 kbps = 1000 bit/s. Logo F = 4 Gbit = 4 × 1024³ = 4 294 967 296 bits, us = 10⁹ bit/s, dmin = 10⁸ bit/s e ui = 1, 5 ou 10 × 10⁶ bit/s.

- F/us = 4 294 967 296 / 10⁹ = 4,29 s
- F/dmin = 4 294 967 296 / 10⁸ = 42,95 s
- C/S, N = 100: N·F/us = 429,50 s, que é maior que 42,95 s, logo D = 429,50 s
- P2P, N = 100, ui = 5 Mbps: N·F/(us + N·ui) = 4,295×10¹¹ / 1,5×10⁹ = 286,33 s, maior que 4,29 s e 42,95 s, logo D = 286,33 s

| N | C/S (qualquer ui) | P2P, ui = 1 Mbps | P2P, ui = 5 Mbps | P2P, ui = 10 Mbps |
| --- | --- | --- | --- | --- |
| 10 | 42,95 s | 42,95 s | 42,95 s | 42,95 s |
| 100 | 429,50 s | 390,45 s | 286,33 s | 214,75 s |
| 1000 | 4294,97 s | 2147,48 s | 715,83 s | 390,45 s |

Com N = 10 o termo do conjunto dá 42,52 / 40,90 / 39,05 s, que é menor que F/dmin = 42,95 s; por isso manda o download do cliente mais lento e C/S e P2P empatam. Se o teu enunciado usar 1 Gbit = 10⁹ bits (F = 4×10⁹), os valores ficam: C/S = 40 / 400 / 4000 s; P2P com N = 100 = 363,64 / 266,67 / 200 s; P2P com N = 1000 = 2000 / 666,67 / 363,64 s; N = 10 = 40 s em tudo.

Conclusões para escrever:

- Em C/S o tempo cresce linearmente com N (gargalo = upload do servidor) e não depende de ui.
- Em P2P cada peer que chega traz capacidade de upload, por isso o tempo cresce muito mais devagar e melhora com ui maior (auto-escalabilidade).
- Com N pequeno e dmin baixo, o limite é o download do cliente mais lento e os dois modelos empatam.
- P2P nunca é pior que C/S; só é estritamente melhor quando N·F/us (C/S) passa o limite de F/dmin.

### Ficha 1, questão 3, versão 25/26 (us = 2 Gbps, di = 200 Mbps, ui = 2, 10 e 20 Mbps)

Mesmo método, com F = 4 × 1024³ bits, F/us = 2,15 s e F/dmin = 21,47 s. Os valores são exatamente metade dos da versão 22/23, porque todos os débitos dobram.

| N | C/S (qualquer ui) | P2P, ui = 2 Mbps | P2P, ui = 10 Mbps | P2P, ui = 20 Mbps |
| --- | --- | --- | --- | --- |
| 10 | 21,47 s | 21,47 s | 21,47 s | 21,47 s |
| 100 | 214,75 s | 195,23 s | 143,17 s | 107,37 s |
| 1000 | 2147,48 s | 1073,74 s | 357,91 s | 195,23 s |

Com N = 10 o termo do conjunto dá 21,26 / 20,45 / 19,52 s, menor que F/dmin, por isso manda o download do cliente mais lento e os dois modelos empatam. As conclusões são as mesmas de cima.

### Respostas rápidas aos V/F desta pergunta

| Afirmação | Resposta | Porquê |
| --- | --- | --- |
| Qualquer que seja o upload dos clientes, demora no mínimo F/us (o servidor é o gargalo) | V | F/us é limite inferior em C/S (como N·F/us) e em P2P |
| Em C/S o upload dos clientes afeta o tempo de distribuição | F | ui não aparece em D\_CS |
| Em P2P o tempo é sempre menor que em C/S | F | é menor ou igual; empata quando F/dmin domina ou N = 1 |
| Em P2P, aumentar ui reduz o tempo | V | só enquanto o termo N·F/(us+Σui) for o maior |
| Em C/S, aumentar us reduz o tempo | V | só enquanto N·F/us for o maior |
| Em C/S, aumentar dmin reduz o tempo | depende | só reduz se F/dmin for o termo maior; se N·F/us for o maior, dmin é irrelevante |

### Contas de multimédia (fichas 3 e slides)

| Pergunta | Conta | Resultado |
| --- | --- | --- |
| Volume de 1 h de vídeo a 4 Mbps (Monstro) | 4×10⁶ × 3600 = 14,4×10⁹ bit ÷ 8 | 1,8×10⁹ B = 1800 MB |
| Volume de 1 h de áudio a 200 kbps (Bela) | 200×10³ × 3600 = 720×10⁶ bit ÷ 8 | 90 MB (20 vezes menos) |
| Débito PCM: 16 000 amostras/s, 1024 níveis | 1024 = 2¹⁰ → 10 bit/amostra; 16 000 × 10 | 160 kbps |
| Atraso inicial (buffering delay): servidor a 2 Mbps, playout após 8 Mbit | 8 Mbit ÷ 2 Mbps | 4 s |
| Voz: chunk de 20 ms a 64 kbps | 64 000 × 0,02 ÷ 8 | 160 bytes |
| Voz com cabeçalhos RTP 12 + UDP 8 + IP 20 | (160 + 40) × 8 ÷ 0,02 | 80 kbps na rede |
| FEC simples com n chunks | n + 1 chunks enviados; overhead 1/n | n = 4 → +25 %; n = 10 → +10 %; recupera no máximo 1 perda por grupo de n+1 |
| RTCP: emissor a 2 Mbps | 5 % de 2 Mbps = 100 kbps; 75 % receptores, 25 % emissor | 75/R kbps por receptor (R = 15 → 5 kbps); emissor 25 kbps |

Outros débitos de referência dos slides: telefone 8000 amostras/s × 8 bit = 64 kbps; CD 1,411 Mbps; MP3 96 a 160 kbps; MPEG-1 1,5 Mbps; MPEG-2 (DVD) 3 a 6 Mbps; MPEG-4 de 64 kbps a 12 Mbps.

### Playout adaptativo (VoIP), com um exemplo para treinar

```latex
d_i = (1-\alpha)\,d_{i-1} + \alpha\,(r_i - t_i)
```

```latex
v_i = (1-\beta)\,v_{i-1} + \beta\,\lvert r_i - t_i - d_i \rvert
```

```latex
\text{playout}_i = t_i + d_i + K\,v_i
```

ti = timestamp (instante de envio), ri = instante de receção, di = estimativa do atraso, vi = desvio médio. Calcula-se para todos os pacotes, mas só se usa no primeiro pacote de cada talk spurt; os restantes tocam de 20 em 20 ms. Exemplo inventado: d(i−1) = 60 ms, v(i−1) = 10 ms, ri − ti = 80 ms, α = β = 0,1, K = 4. Então di = 0,9 × 60 + 0,1 × 80 = 62 ms; vi = 0,9 × 10 + 0,1 × |80 − 62| = 10,8 ms; playout = ti + 62 + 4 × 10,8 = ti + 105,2 ms.

Playout fixo: o chunk com timestamp t toca em t + q; se chegar depois de t + q conta como perdido (q grande = menos perdas mas pior interatividade).

## Desenho de multicast: receita e exemplos completos

Primeiro descobre o protocolo pelas pistas do enunciado, depois segue a receita de mensagens e desenha a árvore a partir do router adjacente à fonte (ou do RP). Os exemplos abaixo usam uma topologia inventada, por isso decora o método e não os nomes dos routers.

### 1. Que protocolo é? Pistas do enunciado

| Pista no enunciado | Protocolo | Árvore | O que desenhas |
| --- | --- | --- | --- |
| RP / Rendezvous Point, joins dos receptores, (\*,G), sparse, poucos receptores espalhados | PIM-SM (opt-in) | partilhada (RPT) por defeito | IGMP Report, PIM (\*,G) Join, Register (dados encapsulados em unicast até ao RP), Prune ao sair |
| flood, prune, graft, dense, a maioria quer receber, (S,G) | PIM-DM (opt-out) | source-based, uma por fonte | dados inundados, Prune (S,G), Graft (S,G) e Graft-Ack |
| receptor pede grupo + fonte (S,G) | SSM / source-based opt-in | source-based | Join (S,G) de router em router até ao router adjacente à fonte |

Notação: (\*,G) = qualquer fonte, grupo G, logo árvore partilhada; (S,G) = só a fonte S, grupo G, logo árvore por fonte. É esta a diferença que o relato escreve como (S,\*) ou (S,X).

### 2. Regras que valem pontos no desenho

- A árvore desenha-se com routers: raiz = router adjacente à fonte (source-based) ou o RP (partilhada). Os slides desenham assim (árvore enraizada em R3, S2 envia diretamente para a raiz). A ligação fonte → primeiro router desenha-se como seta simples; em PIM-SM o caminho fonte → RP é tracejado e rotulado como dados encapsulados (unicast).
- Mensagens de controlo (Join, Prune, Graft) vão para montante (upstream, em direção à fonte ou ao RP); os dados vão para jusante. Usa duas canetas: uma cor para controlo, outra para dados.
- Um Join pára no primeiro router que já está na árvore; só se acrescenta o ramo novo.
- Um Prune só é enviado quando o router já não tem membros locais nem routers a jusante interessados; se ainda os tem, não envia nada.
- RPF: um router só aceita dados pela interface que aponta para a fonte (ou para o RP, em (\*,G)); chegadas por outra interface são descartadas.
- Faz um esquema por alínea: mensagens trocadas + árvore resultante no fim.

### 3. Topologia dos exemplos

```
   S1           S2
   |            |
   R1           R2
   |\           |
   | \_________ R3 (RP) ---- R5 ---- C5
   |            |
   +----------- R4 ---- C1
```

Ligações (custo 1 cada): R1–R3, R1–R4, R2–R3, R3–R4, R3–R5. S1 e S2 enviam para o mesmo grupo G. R4 serve a LAN de C1 e R5 a LAN de C5. Em PIM-SM o RP é R3. Repara que S1 → R4 tem caminho curto direto (R1–R4, 1 salto) mas o caminho pela árvore partilhada é R1–R3–R4 (2 saltos).

### 4. Exemplo PIM-SM (opt-in, árvore partilhada, RP = R3)

Antes de haver receptores nada é entregue: R1 e R2 registam as fontes no RP e o RP descarta os dados (Register-Stop).

**a) C1 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Report (G) | R4 passa a ter um membro local e é o router designado (DR) |
| 2 | R4 → R3: PIM (\*,G) Join | enviado pela interface RPF em direção ao RP |
| 3 | (em R3) | R3 cria estado (\*,G) com saída para R4 |
| 4 | S1 → R1 dados; R1 → R3 Register (encapsulado, unicast) | R3 desencapsula e envia por R4 até C1; S2 igual via R2 → R3 |

Árvore no fim: R3 → R4 → C1. Dados de S1 e S2 chegam a C1 por R3.

**b) C5 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C5 → R5: IGMP Report (G) | R5 é DR da sua LAN |
| 2 | R5 → R3: PIM (\*,G) Join | R3 já está na árvore (é a raiz): só acrescenta a saída para R5; o Join não vai mais acima |

Árvore no fim: R3 → R4 → C1 e R3 → R5 → C5. R3 replica os dados de S1 e S2 para R4 e R5. A árvore antiga não muda.

**c) C1 sai**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Leave Group (v2), ou C1 deixa de responder às Queries | R4 verifica que já não há membros |
| 2 | R4 → R3: PIM (\*,G) Prune | R3 retira a saída para R4 |
| 3 | (em R3) | R3 mantém a saída para R5, porque C5 continua a querer receber |

Árvore no fim: R3 → R5 → C5.

Extras de PIM-SM: é soft-state (os Joins são retransmitidos periodicamente, senão o estado expira); o último router pode trocar para a árvore por fonte (S,G) para encurtar o caminho (S1 → R4 passa a ser R1 → R4) e evitar o encapsulamento.

### 5. Exemplo PIM-DM (opt-out, uma árvore por fonte)

Fase inicial: a fonte envia e a rede é inundada. S1 → R1 → (R3 e R4); R3 → (R2 e R5). R4 recebe S1 por R1 (interface RPF, aceita) e por R3 (falha o RPF: descarta e envia Prune por essa interface). R2, R4 e R5 não têm receptores e enviam Prune (S1,G) a montante; R3 fica sem ninguém a jusante e faz Prune a R1. O mesmo para S2. No fim está tudo podado.

**a) C1 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Report (G) | R4 quer receber |
| 2 | R4 → R1: Graft (S1,G); R1 → R4: Graft-Ack | R4 chega a S1 por R1 (interface RPF); R1 volta a enviar S1 para R4 |
| 3 | R4 → R3: Graft (S2,G); R3 → R2: Graft (S2,G); acks de volta | o caminho de R4 para S2 é por R3 e R2; cada router podado repete o Graft para montante |

Árvores: S1: R1 → R4 → C1. S2: R2 → R3 → R4 → C1.

**b) C5 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C5 → R5: IGMP Report (G) | R5 quer receber |
| 2 | R5 → R3: Graft (S1,G); R3 → R1: Graft (S1,G); acks | R3 estava podado para S1, por isso propaga o Graft até R1 |
| 3 | R5 → R3: Graft (S2,G); Graft-Ack | R3 já recebe S2 (por causa de R4): só acrescenta a saída para R5 |

Árvores: S1: R1 → {R4 → C1, R3 → R5 → C5}. S2: R2 → R3 → {R4 → C1, R5 → C5}.

**c) C1 sai**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Leave | R4 fica sem membros |
| 2 | R4 → R1: Prune (S1,G); R4 → R3: Prune (S2,G) | R1 retira R4 (mantém R3 para S1); R3 retira R4 (mantém R5 para S2) |

Árvores: S1: R1 → R3 → R5 → C5. S2: R2 → R3 → R5 → C5.

Extras de PIM-DM: o estado de Prune tem timeout, por isso os dados voltam a ser inundados e há novo Prune; o Graft é o único caso do PIM com confirmação explícita (Graft-Ack); todos os routers guardam estado por fonte (má escalabilidade).

### 6. SSM / source-based opt-in

O receptor indica (S,G). O seu router envia Join (S,G) pela interface RPF, de router em router, até ao router adjacente à fonte; a árvore é uma por fonte, sem RP e sem encapsulamento. Entrar e sair funciona como em PIM-SM, mas com (S,G) em vez de (\*,G), e há uma árvore por cada fonte.

### 7. V/F típicos ligados a este desenho

| Afirmação | Resposta | Porquê |
| --- | --- | --- |
| Independentemente da árvore, o tempo até chegar ao cliente é sempre o mesmo | F | na partilhada os dados passam pelo RP (S1 → R1 → R3 → R4, 2 saltos, mais o Register); na por fonte vão direto (R1 → R4, 1 salto) |
| Se um cliente novo entra e já há um nó da árvore perto, o conteúdo chega em cerca de um RTT desse nó ao cliente | V | o Join sobe só até ao primeiro router já na árvore e os dados descem; a árvore não é reconstruída |
| Quando um receptor entra, a árvore é reconstruída desde a raiz | F | só se acrescenta o ramo novo |
| Quando um receptor sai, o Prune vai sempre até à raiz | F | pára no primeiro router que ainda tem outros receptores |
| PIM-DM precisa de RP | F | é opt-out, só usa árvores por fonte |
| Em PIM-DM os dados voltam a chegar a ramos já podados | V | o estado de Prune expira (timeout) |
| Em PIM-SM uma fonte nova obriga a construir uma árvore nova | F | a árvore partilhada serve todas as fontes; só muda o Register para o RP |

## Verdadeiro/Falso

Primeiro as afirmações lembradas do teste do ano passado, pela ordem do relato, e depois um banco por tema para treinar. Onde o relato é vago digo de que palavra depende a resposta.

### Do relato do teste

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| Dois processos podem usar a mesma porta se um usar UDP e o outro TCP | V | o socket é identificado por protocolo + IP + porta; TCP e UDP têm espaços de portas independentes |
| As entidades do Skype são supernós e clientes | V | clientes (SC) e supernós (SN) com overlay entre SNs; há ainda um servidor de login centralizado, por isso se disser "apenas" é F |
| No BitTorrent, ao conjunto de PCs chama-se trackers | F | o conjunto de peers que trocam chunks é o torrent; o tracker é o servidor que regista os peers e dá a lista |
| Enter deep é a melhor forma de escalar a transmissão de vídeo | F se disser "a melhor" ou "a única" | enter deep e bring home são as duas formas de CDN, com trade-offs (enter deep fica a \~1 salto dos utilizadores mas tem muitos mais servidores para gerir); o que não escala é o mega-server único |
| Um terminal SIP tem um agent cliente (UAC) e um agent servidor (UAS) | V | UAC emite pedidos, UAS recebe e responde |
| Com piggyback de grau N perdem-se até N−1 pacotes anteriores | depende | nos slides o pacote n leva cópias de baixa qualidade dos chunks anteriores (n−1, n−2...); se cada pacote leva N cópias recuperas N perdas consecutivas, se "grau N" incluir o próprio chunk são N−1. Em qualquer caso a recuperação é em qualidade pior e gasta mais largura de banda |
| FEC simples com n chunks recupera até 2 perdas | F | envia n+1 chunks (XOR) e recupera no máximo 1 perda entre os n+1 |
| Com interleaving não existe overhead | V se for overhead de redundância; F se incluir atraso | não há bits redundantes, mas aumenta a latência e o atraso de playout |
| O timestamp do pacote RTP está ligado ao instante de amostragem (do vídeo/áudio) e não ao instante de envio | V | reflete o instante de amostragem do primeiro byte do pacote |
| Desvantagem do RTP: por cada stream multimédia é preciso criar uma sessão RTP | F | cada stream pode ter a sua sessão ou ir misturado (MPEG mistura áudio e vídeo); as desvantagens reais são: sem reserva de largura de banda, sem QoS, sem garantia de entrega |
| Quantos mais clientes RTP, mais tráfego RTCP gera cada um | F | o total cresce com o número de participantes, mas cada um reduz o seu (75/R kbps cada receptor) para o RTCP ficar em 5 % |
| RTP e SIP funcionam diretamente sobre IP | F | RTP vai dentro de UDP; SIP corre sobre UDP, TCP, TLS ou SCTP |
| SCTP: multihoming serve para balanceamento de carga | F | serve para redundância e robustez; os novos dados vão só para o destino primário |
| SCTP: multistreaming evita o head-of-line blocking entre streams | V | até 64k streams ordenados independentes numa associação |

### Banco por tema: aplicação, P2P e CDN

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O endereço IP chega para identificar o processo destinatário | F | é preciso IP + porta |
| Numa aplicação P2P não há processos cliente nem servidor | F | cada peer tem os dois |
| Em C/S os clientes comunicam diretamente entre si | F | só com o servidor, que está sempre ligado e tem IP permanente |
| O TCP garante débito mínimo e atraso máximo | F | só dá fiabilidade, controlo de fluxo e de congestão |
| O UDP faz controlo de congestão e de fluxo | F | não faz, nem ligação, nem fiabilidade |
| BitTorrent pede primeiro os chunks mais raros | V | rarest first |
| BitTorrent envia chunks aos 4 peers que lhe dão melhor débito, mais um unchoke otimista | V | tit-for-tat; reavalia de 10 em 10 s e escolhe um peer aleatório de 30 em 30 s |
| Em P2P o servidor tem de estar sempre ligado | F | a auto-escalabilidade vem de os peers também servirem |
| Um mega-server único escala bem para milhões de utilizadores | F | ponto único de falha, congestão, caminho longo, muitas cópias no link de saída |

### Banco por tema: streaming e vídeo

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| No DASH a inteligência está no cliente | V | decide quando pedir, a que taxa e a que servidor |
| No DASH o servidor divide o vídeo em chunks, cada um em várias taxas, e há um manifest file | V | o manifest dá os URLs dos chunks |
| Em streaming HTTP o servidor pode enviar sempre mais depressa que o consumo | F | o buffer do cliente enche e o servidor fica limitado à taxa de consumo |
| HTTP/TCP passa mais facilmente por firewalls do que UDP | V | e dispensa servidor de controlo separado |
| Streaming sobre UDP envia a taxa independente da congestão e precisa de RTP/RTCP e RTSP | V | recuperação de erros é no nível aplicacional |
| Se a taxa de preenchimento x for menor que a de reprodução r o buffer esvazia e o vídeo congela | V | com x > r não esvazia, desde que o atraso inicial seja suficiente |
| Maior atraso inicial de playout reduz o risco de starvation | V | mas o utilizador espera mais |
| Redundância espacial é dentro da imagem e temporal entre imagens | V | espacial: cor + nº de repetições; temporal: só as diferenças para a frame anterior |
| CBR varia a taxa de codificação e VBR é constante | F | é ao contrário |
| Em streaming HTTP, reposicionar o vídeo faz novo GET com byte-range | V | e o conteúdo já em buffer pode ser desperdiçado |

### Banco por tema: VoIP e Skype

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| Em VoIP, menos de 150 ms é bom e mais de 300 ms é mau | V | inclui atrasos de aplicação e de rede |
| Um pacote que chega depois de t + q conta como perdido | V | playout fixo |
| q maior dá menos perdas e melhor interatividade | F | menos perdas, mas pior interatividade |
| O playout adaptativo ajusta o atraso no início de cada talk spurt | V | os silêncios são comprimidos ou alongados |
| Novo talk spurt: diferença de timestamps > 20 ms e números de sequência sem falhas | V | com perdas olha-se aos dois |
| ACK/NAK é a melhor forma de recuperar voz perdida | F | cada ACK/NAK custa cerca de 1 RTT; usa-se FEC |
| FEC simples aumenta a largura de banda em 1/n | V | n+1 chunks por n |
| Interleaving não tem redundância mas aumenta a latência | V |  |
| No Skype, com Alice e Bob atrás de NAT, a chamada passa pelos supernós | V | cada um mantém ligação aberta ao seu SN; o NAT não deixa entrar ligações de fora |

### Banco por tema: SIP, RTP e RTCP

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O SIP transporta o áudio e o vídeo da chamada | F | é só sinalização; os dados vão por RTP ou outro |
| A porta SIP por omissão é 5060 | V |  |
| O proxy server usa pesquisas recursivas e o redirect server iterativas | V | como no DNS |
| O registrar guarda no location service o mapa endereço SIP para IP atual | V | é como o DNS mas para IPs dinâmicos |
| 606 Not Acceptable: o Bob não tem o codec e a Alice reenvia INVITE com outro | V |  |
| O SDP vai no corpo da mensagem SIP e descreve streams, endereços, portas, payload types e tempos | V |  |
| O CANCEL desfaz uma chamada já estabelecida | F | só termina um pedido pendente; para terminar usa-se BYE |
| O RTP garante entrega em tempo real e QoS | F | só dá timestamp, nº de sequência e tipo de payload |
| O canal RTCP usa a porta RTP + 1 | V |  |
| No cabeçalho RTP: payload type 7 bits, nº de sequência 16, timestamp 32, SSRC 32 | V |  |
| Se uma frame ocupa vários pacotes RTP, o timestamp mantém-se e o nº de sequência sobe | V |  |
| O RTCP limita-se a 5 % da largura de banda da sessão, 75 % para receptores e 25 % para o emissor | V |  |
| O RTCP permite sincronizar áudio e vídeo | V | o Sender Report traz o timestamp RTP e o wall-clock |
| A recuperação de dados perdidos no RTP faz-se na camada de transporte | F | faz-se ao nível da aplicação |

### Banco por tema: SCTP e QUIC

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O SCTP preserva as fronteiras das mensagens e o TCP não | V | framing por chunks |
| O SCTP só faz entrega ordenada | F | também permite entrega não ordenada |
| O SCTP usa handshake de 3 vias como o TCP | F | 4 vias: INIT, INIT-ACK com cookie, COOKIE-ECHO, COOKIE-ACK |
| O cookie do SCTP protege contra SYN flood | V | não se aloca memória antes de validar o cookie |
| Um endpoint SCTP tem vários IPs e várias portas | F | vários IPs, uma só porta |
| O SCTP monitoriza os caminhos com heartbeats | V | e muda de IP em caso de falha |
| O QUIC corre sobre UDP, integra TLS e faz o seu controlo de congestão | V | é a base do HTTP/3 |
| O QUIC elimina o HOL blocking, multiplexa streams, tem handshake mais rápido e migra de caminho | V |  |
| O HTTP/3 corre sobre TCP | F | corre sobre QUIC, que usa UDP |

### Banco por tema: multicast

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O IGMP é usado entre routers | F | é entre hosts e o router da LAN (MLD em IPv6) |
| O IGMPv2 traz Leave Group e eleição do querier; o v3 filtra fontes | V |  |
| O SSM exige árvores source-based | V | o receptor indica grupo + fonte |
| Source-based: raiz no router adjacente à fonte, caminhos eficientes, má escalabilidade com muitas fontes | V |  |
| Partilhada: join (\*,G), raiz no RP, caminhos ineficientes, boa com muitas fontes | V |  |
| O PIM-SM é opt-in e soft-state e o PIM-DM é opt-out | V |  |
| O PIM-DM é indicado para domínios grandes com poucos receptores | F | má escalabilidade; serve domínios pequenos com receptores densos |
| No RPF, pacotes que chegam por interface diferente da do upstream são descartados | V | evita duplicados e loops |

## Desenvolvimento: respostas modelo

Cada resposta está escrita para ser lida e reproduzida: uma frase de abertura com a ideia central, os pontos-chave por ordem e, quando faz sentido, uma frase de conclusão. Começo pelas duas perguntas que saíram no teste do ano passado e depois sigo as fichas 1 e 2 (as 3 e 4 vêm a seguir).

### Pergunta do teste: DASH em vez de streaming HTTP simples

**Resposta.** No streaming HTTP simples o cliente pede o ficheiro com um GET e o servidor envia-o à velocidade máxima que o TCP deixar, numa única qualidade. Como o débito de preenchimento varia com o controlo de congestão do TCP, se ficar abaixo da taxa de reprodução o buffer do cliente esvazia e o vídeo congela; e a mesma codificação serve mal clientes muito diferentes (ligação fixa ou móvel).

No DASH (Dynamic Adaptive Streaming over HTTP):

- O servidor divide o vídeo em chunks e guarda cada chunk codificado em várias taxas, replicado em nós de CDN; um manifest file dá os URLs dos chunks.
- O cliente mede periodicamente a largura de banda até ao servidor, consulta o manifest, pede um chunk de cada vez e escolhe a maior taxa sustentável naquele momento, podendo mudar de taxa ao longo do tempo.
- A inteligência está no cliente: decide quando pedir (para não ter starvation nem overflow do buffer), que qualidade pedir e a que servidor (o mais próximo ou com mais largura de banda).

Vantagens do DASH: adapta-se à rede e por isso congela menos; serve clientes heterogéneos; continua a usar HTTP/TCP (passa firewalls, aproveita caches e CDNs, não precisa de servidor de controlo); o servidor fica simples. Custo: mais armazenamento (várias versões) e qualidade variável ao longo do vídeo.

### Pergunta do teste: motivações do SCTP e do QUIC

**SCTP.** Nasceu em 1998 no grupo SIGTRAN do IETF, para transportar sinalização telefónica de forma fiável na Internet, onde o TCP mostrou quatro problemas:

- Head-of-line blocking: o TCP garante fiabilidade e ordem estrita; apps que só precisam de fiabilidade, ou de ordem parcial, ficam bloqueadas à espera de um segmento perdido.
- Orientação ao byte-stream: as apps têm de delimitar as suas mensagens e usar push; o SCTP preserva as fronteiras das mensagens (framing).
- Falta de multihoming: um socket TCP liga um IP a outro IP, o que dificulta alta disponibilidade com hosts com várias interfaces; o SCTP usa um conjunto de IPs por endpoint, para redundância.
- Vulnerabilidade a DoS: o handshake de 3 vias deixa ligações semi-abertas (SYN flood); o SCTP usa 4 vias com cookie.

**QUIC.** Nasceu na Google (2012) e está normalizado no RFC 9000 (2021); é a base do HTTP/3. A motivação é entregar e mostrar conteúdo web depressa, resolvendo os mesmos defeitos do TCP que motivaram o SCTP:

- Remover o head-of-line blocking e multiplexar várias streams independentes na mesma ligação.
- Ligações mais rápidas: o handshake junta a negociação de transporte e de criptografia, com poucos RTTs.
- Mais segurança: integra o TLS.
- Migração de caminho: a ligação não fica presa a um só caminho (por exemplo, Wi-Fi para 4G).
- Corre sobre UDP e implementa ele próprio fiabilidade e controlo de congestão (com controlo de fluxo por créditos).

Semelhança para dizer na conclusão: SCTP e QUIC procuram o mesmo (fiabilidade sem o bloqueio e as limitações do TCP); o SCTP fez isso com um protocolo novo sobre IP, o QUIC fez sobre UDP.

### Ficha 1, questão 1: cliente-servidor vs peer-to-peer

**a) Diferenças e papel das entidades.** No modelo cliente-servidor o servidor está sempre ligado, tem IP permanente e usa data centers para escalar; os clientes comunicam só com o servidor, podem estar ligados de forma intermitente, ter IP dinâmico e não falam diretamente uns com os outros. No modelo P2P não há servidor sempre ligado: sistemas finais arbitrários comunicam diretamente, cada peer pede serviço a outros peers e presta serviço a outros peers (tem processo cliente e processo servidor), está ligado de forma intermitente e muda de IP.

**b) Vantagens, desvantagens e casos de aplicação.**

|  | Cliente-servidor | P2P |
| --- | --- | --- |
| Vantagens | gestão simples e centralizada; segurança e controlo num só ponto; qualidade previsível | auto-escalabilidade (cada peer traz capacidade); mais barato, sem servidor central; mais robusto, sem ponto único de falha |
| Desvantagens | o servidor é gargalo e ponto único de falha; custo de servidores e largura de banda; o tempo cresce com N | gestão complexa (peers intermitentes, IPs mutantes); segurança depende dos peers; desempenho depende dos recursos de cada peer |
| Casos | web (HTTP), e-mail, bancos, serviços com controlo central | BitTorrent, Skype, distribuição de ficheiros grandes |

### Ficha 1, questão 2: requisitos das aplicações

| Tipo de aplicação | Débito | Atraso e jitter | Perda de dados | Exemplos |
| --- | --- | --- | --- | --- |
| Web browsing | elástico (usa o que houver) | pouco sensível; toleram-se segundos | não tolera (usa TCP) | HTTP, Chrome |
| Multimedia streaming (armazenado) | vídeo cerca de 1,5 a 6 Mbps (MPEG-4: 64 kbps a 12 Mbps); áudio 96 a 160 kbps | sensível ao jitter, absorvido pelo buffer (atraso inicial de poucos segundos) | tolera alguma perda | YouTube, Netflix, Spotify |
| VoIP | baixo e constante: 64 kbps (G.711) ou 5,3 kbps (G.723.1) | muito sensível: menos de 150 ms bom, mais de 300 ms mau | tolera 1 a 10 % | Skype, WhatsApp |
| File transfer/sharing | elástico, quanto mais melhor | insensível | não tolera | FTP, BitTorrent |
| Interactive games | poucos kbps | muito sensível (dezenas de ms) | tolera pouca perda | jogos online multiplayer |
| Video conferencing | vídeo 10 kbps a 5 Mbps mais áudio | muito sensível, mesmos limites do VoIP | tolera alguma perda | Zoom, Teams |

A questão 3 (tempos de distribuição) está resolvida na secção Cálculos resolvidos.

### Ficha 2, questão 1: árvores de distribuição multicast

**a) Diferença e entidades.** Numa árvore por fonte ativa (source-based) cada fonte tem a sua árvore, separada das restantes e enraizada no router adjacente à fonte; o router que quer receber tem de indicar fonte e grupo (S,G). Numa árvore partilhada há uma única árvore para todas as fontes de um grupo, enraizada num ponto escolhido, o Rendezvous Point (RP); o router só indica o grupo (\*,G). Entidades: fontes, router adjacente à fonte, routers multicast, RP (só na partilhada), receptores e o router designado da LAN, que recebe os IGMP Reports dos hosts.

**b) Construção.**

- Source-based: o router com um membro interessado envia um Join (S,G) para o router a montante (upstream) determinado pelo RPF (com a MRIB do PIM), e assim de router em router até ao router adjacente à fonte. Em opt-out (PIM-DM) a árvore constrói-se ao contrário: inunda-se tudo e os routers sem interesse enviam Prune (S,G).
- Partilhada: o router com um membro envia Join (\*,G) em direção ao RP (pré-configurado ou eleito). As fontes enviam os dados encapsulados em unicast para o RP (Register), que os desencapsula e envia pela árvore (unidirecional).

**c) Vantagens e desvantagens de desempenho.**

|  | Source-based | Partilhada |
| --- | --- | --- |
| Vantagens | caminhos eficientes e curtos, menor atraso | um só estado por grupo; boa escalabilidade com muitas fontes |
| Desvantagens | estado por fonte em todos os routers; má escalabilidade com muitas fontes | caminhos ineficientes (passam pelo RP); encapsulamento e desencapsulamento; é preciso escolher o RP |

### Ficha 2, questão 2: PIM-SM e PIM-DM

**Resposta.** Os dois modos existem porque os receptores de um grupo podem estar espalhados de formas muito diferentes e nenhum método serve bem os dois casos.

- PIM-DM (Dense Mode): opt-out, árvores por fonte. Assume que a maioria dos domínios quer receber, inunda os dados e poda (Prune) quem não quer; os Graft reativam ramos. É eficiente quando os receptores são muitos e densos, não precisa de RP, mas todos os routers guardam estado por fonte e não escala. Exemplos: um campus ou rede empresarial pequena onde a maioria vê o mesmo canal; a rede de um hotel ou de um edifício.
- PIM-SM (Sparse Mode): opt-in, árvore partilhada por defeito (com opção de árvores por fonte), soft-state. Só encaminha tráfego depois de um router a jusante o pedir. Escala bem e não desperdiça largura de banda onde não há receptores, mas exige RP e encapsulamento. Exemplos: distribuição de IPTV ou videoconferência entre muitos sítios distantes, tráfego multicast numa WAN ou no operador, onde poucos receptores estão dispersos.

### Ficha 3, áudio e vídeo

**Questão 1: Monstro (vídeo a 4 Mbps) e Bela (áudio a 200 kbps), 1 hora cada.** Volume: vídeo 4 Mbps × 3600 s = 14,4 Gbit = 1800 MB; áudio 200 kbps × 3600 s = 720 Mbit = 90 MB; o vídeo transfere 20 vezes mais dados. Sensibilidade (assumindo streaming de conteúdo armazenado): ambos são sensíveis ao jitter, mas o buffer no cliente absorve-o, por isso aceitam um atraso inicial de alguns segundos (ao contrário da voz conversacional, que exige menos de 150 ms). Ambos toleram alguma perda. Como o vídeo precisa de muito mais débito, é o mais afetado por quedas de largura de banda: se o débito médio de chegada ficar abaixo de 4 Mbps o buffer esvazia e o vídeo congela; o áudio, mais leve, raramente chega a esvaziar o buffer.

**Questão 2: dois tipos de redundância em vídeo.**

- Espacial (dentro da imagem): pixels vizinhos parecem-se. Em vez de enviar N valores da mesma cor, envia-se a cor e o número de repetições N.
- Temporal (entre imagens): frames consecutivas são muito parecidas. Em vez de enviar a frame i+1 completa, enviam-se só as diferenças em relação à frame i.
- Aproveitar as duas reduz muito o número de bits (por exemplo, MPEG-4 vai de 64 kbps a 12 Mbps) e a taxa passa a variar com o conteúdo (VBR: cenas estáticas comprimem mais, cenas com muito movimento comprimem menos).
- Benefício: grande redução de débito e de armazenamento. Custo: processamento para codificar e descodificar, taxa variável (tráfego em rajadas), dependência entre frames (uma perda afeta as seguintes) e, nas compressões com perdas, alguma perda de qualidade.

**Questão 3: PCM.** 16 000 amostras/s × 10 bit/amostra (1024 níveis = 2¹⁰) = 160 kbps.

**Questão 4: três categorias de aplicações multimédia.**

| Categoria | Descrição | Exemplos |
| --- | --- | --- |
| Streaming de áudio/vídeo armazenado | pode começar a reproduzir antes de descarregar o ficheiro todo; o servidor pode enviar mais depressa do que se reproduz, por isso há buffer no cliente | YouTube, Netflix, Hulu |
| Voz/vídeo conversacional sobre IP | interatividade entre pessoas; o atraso tolerado é muito baixo (menos de 150 ms) | Skype, Zoom, Viber, WhatsApp |
| Streaming de áudio/vídeo ao vivo | conteúdo gerado em direto, sem ficheiro já armazenado; usa RTP/RTCP e SIP | jogo de futebol em direto |

### Ficha 3, vídeo streaming

**Questão 1a: duas soluções sobre HTTP.** (1) HTTP simples (HTTP GET): o cliente pede o ficheiro e o servidor envia-o à velocidade máxima que o TCP permitir, com buffer no cliente; reposicionar o vídeo faz novo GET com cabeçalho byte-range. (2) DASH (Dynamic Adaptive Streaming over HTTP, a que a Apple chama HLS): vídeo em chunks, cada um em várias taxas, manifest file com os URLs, cliente que mede a largura de banda e escolhe a taxa e o servidor de cada chunk.

**Questão 1b: desempenho.**

|  | HTTP simples | DASH |
| --- | --- | --- |
| Qualidade | uma só taxa de codificação | adapta a taxa à largura de banda disponível |
| Quando a rede piora | x < r: buffer esvazia e o vídeo congela | baixa a qualidade do chunk seguinte e evita paragens |
| Clientes diferentes | mesma qualidade para todos | cada um recebe a taxa que consegue sustentar |
| Servidor | taxa limitada pelo consumo do cliente (buffer cheio) | servidor simples; cliente escolhe também o servidor CDN mais próximo |
| Custo | menos armazenamento | várias versões de cada chunk |

**Questão 2: inconvenientes do streaming sobre UDP.**

- O servidor envia a taxa constante, alheio à congestão; se a largura de banda descer abaixo da taxa de codificação há congelamentos, perda de frames e má experiência, e cabe à aplicação adaptar-se.
- Precisa de controlo adicional: uma ligação RTSP separada para pausa, retoma e reposicionamento, e RTP/RTCP para payloads e estatísticas; a recuperação de erros fica na aplicação.
- O UDP pode ser bloqueado por firewalls e middleboxes, e os utilizadores ficam sem vídeo.
- É mais difícil de implementar em larga escala do que HTTP/TCP com CDNs.

**Questão 3: atraso inicial.** O playout começa quando chegam 8 Mbit e o servidor envia a 2 Mbps, logo o atraso é 8 / 2 = 4 s.

### Ficha 3, voz sobre IP

**Questão 1: caracterização.**

- É um serviço conversacional: o atraso fim-a-fim (aplicação + rede) deve ser menor que 150 ms para ser bom; acima de 300 ms é mau.
- O áudio vem em talk spurts a 64 kbps; só se geram pacotes nesses períodos, em chunks de 20 ms (160 bytes) com cabeçalho, em UDP (ou TCP), um segmento a cada 20 ms.
- O IP é best-effort, por isso há perda de rede (congestão) e perda por atraso: um pacote que chega tarde demais para o playout conta como perdido (atraso máximo típico 300 ms).
- Tolera perdas de 1 % a 10 % conforme a codificação e o esconder de perdas, mas é muito sensível ao atraso e ao jitter, que se compensam com playout fixo (t + q) ou adaptativo.
- Escolha de q: q grande dá menos perdas mas pior interatividade; q pequeno o contrário.

**Questão 2: recuperação de perdas (FEC simples).** Retransmitir com ACK/NAK custa cerca de 1 RTT, demasiado para a voz, por isso envia-se redundância (Forward Error Correction). Para cada grupo de n chunks cria-se um chunk extra com o XOR dos n originais e enviam-se n+1 chunks. Se se perder um, reconstrói-se com o XOR dos restantes (com n = 4 e perda de c3: c3 = r ⊕ c1 ⊕ c2 ⊕ c4). Custo: mais 1/n de largura de banda e mais atraso de playout (é preciso esperar pelo grupo); recupera no máximo 1 perda por cada n+1. Alternativas: piggyback de uma stream de menor qualidade (PCM a 64 kbps com GSM a 13 kbps como redundância, ou até mais chunks anteriores) e interleaving (chunks de 20 ms partidos em 4 unidades de 5 ms, misturadas em pacotes diferentes: sem redundância, mas com mais latência).

### Ficha 3, SIP

**Questão 1: objetivos.** O SIP (Session Initiation Protocol, RFC 3261) é um protocolo de controlo (sinalização) ao nível da aplicação para criar, modificar e terminar sessões com um ou mais participantes: chamadas telefónicas pela Internet, distribuição multimédia e conferências. Responde a cinco necessidades: localizar o utilizador (mapear um nome ou e-mail para o IP atual, com mobilidade e vários dispositivos); saber se está disponível; saber as suas capacidades (media e codecs, via SDP); estabelecer a sessão; geri-la (acrescentar media, mudar codec, convidar, transferir ou reter chamadas, terminar). Fornece primitivas e não serviços, e usa RTP para os dados.

**Questão 2: entidades.**

| Entidade | Papel |
| --- | --- |
| User Agent (UA) | em cada terminal; UAC emite pedidos, UAS recebe e responde |
| Proxy Server | cliente e servidor ao mesmo tempo; encaminha pedidos entre clientes, aplica políticas; pesquisa recursiva (como o DNS) |
| Redirect Server | responde com uma lista de URIs alternativos (resposta 3xx) e o cliente tenta de novo; pesquisa iterativa |
| Registrar | aceita pedidos REGISTER e guarda a informação no Location Service |
| Location Service | base de dados com o mapa endereço SIP para endereço IP, usada por proxy e redirect |

**Questão 3: exemplos de estabelecimento de sessão.**

(i) Mesmo domínio (Alice e Bob em domain.com):

1. Bob liga o cliente e envia REGISTER ao registrar, que grava sip:bob@domain.com e o seu IP no Location Service.
2. Alice envia INVITE sip:bob@domain.com ao proxy do domínio, com SDP (o seu IP, porta e codec preferido).
3. O proxy consulta o Location Service e reenvia o INVITE para o IP de Bob.
4. Bob responde 180 Ringing e depois 200 OK, com o seu SDP (IP, porta, codec), pelo proxy até à Alice.
5. Alice envia ACK. A sessão está estabelecida e o áudio vai por RTP/UDP diretamente entre os dois.
6. Para terminar, qualquer um envia BYE e recebe 200 OK.

(ii) Domínios diferentes (jim@umass.edu chama keith@upenn.edu):

1. Jim envia INVITE ao proxy da UMass.
2. O proxy da UMass faz uma pesquisa DNS para encontrar o servidor SIP de upenn.edu e envia-lhe o INVITE.
3. Keith não está registado lá, por isso o servidor responde com um redirecionamento (3xx) a indicar keith@nyu.edu.
4. O proxy da UMass envia o INVITE ao servidor da NYU, que conhece o IP de Keith e reencaminha o INVITE para o cliente de Keith.
5. As respostas (180, 200 OK) voltam por servidores e proxies até Jim, que responde com ACK.
6. Os dados fluem diretamente entre os clientes por RTP.

### Ficha 4, RTP e RTCP

**a) Propósito e articulação.** O TCP não serve para tempo real (ponto-a-ponto, sem temporização, atrasos arbitrários) e o UDP não dá informação de tempo; o RTP suporta o transporte fim-a-fim de dados em tempo real (áudio e vídeo), unicast ou multicast, indo dentro de UDP. O RTCP trabalha com ele: cada participante envia periodicamente pacotes de controlo aos outros, com relatórios sobre o estado do canal de dados. Uma sessão RTP = canal de dados RTP + canal de controlo RTCP, com o mesmo endereço (unicast ou multicast) e um par de portas; o RTCP usa a porta do RTP + 1. O emissor pode adaptar a transmissão com base no feedback.

**b) Porque se chama "tempo-real" se não garante entrega em tempo real?** Porque fornece os mecanismos de que a aplicação precisa para lidar com tempo real: timestamp (reconstrói a temporização e permite calcular o jitter), número de sequência (deteta perdas e reordena), tipo de payload e SSRC (identificam o conteúdo e a fonte). Não reserva largura de banda, não dá QoS e não garante a entrega: os routers veem só UDP/IP best-effort, e a recuperação de perdas fica na aplicação.

**c) Reports do RTCP.**

| Pacote | Conteúdo | Finalidade |
| --- | --- | --- |
| Sender Report (SR) | SSRC, hora atual (wall-clock), nº de pacotes e de octetos enviados | o receptor estima débito e tamanho médio dos pacotes, distingue pausa do emissor de problema de rede e sincroniza áudio e vídeo (timestamp RTP + wall-clock) |
| Receiver Report (RR) | fração de pacotes perdidos, total perdido, maior nº de sequência recebido, jitter médio | o emissor vê a qualidade da receção e ajusta a transmissão (por exemplo, baixa a taxa se houver muita perda) |
| Source Description (SD) | nome, e-mail, SSRC | mapeia o SSRC para o utilizador ou host e identifica os participantes |

Para escalar, o RTCP limita-se a 5 % da largura de banda da sessão (75 % para os receptores, 25 % para o emissor); com mais participantes, cada um envia menos.

### Ficha 4, SCTP e QUIC

**a) Motivação.** Ver a resposta "motivações do SCTP e do QUIC" acima: head-of-line blocking e entrega estritamente ordenada do TCP, orientação ao byte-stream, falta de multihoming, vulnerabilidade a SYN flood (SCTP) e, no QUIC, ligações mais rápidas, segurança integrada e migração de caminho.

**b) Características do SCTP e funcionalidades para a aplicação.** Mantém do TCP a fiabilidade com retransmissões, o controlo de congestão, a orientação à ligação e o full-duplex; acrescenta:

| Funcionalidade | O que é | O que dá à aplicação |
| --- | --- | --- |
| Framing | cada mensagem é um ou mais chunks; preserva as fronteiras | a app lê mensagens inteiras sem marcar registos |
| Entrega ordenada ou não ordenada | fiabilidade separada da ordem | elimina o bloqueio head-of-line |
| Multistreaming | até 64k streams ordenadas independentes numa associação | objetos independentes (página web, áudio e vídeo, ficheiros de um mget) sem se bloquearem |
| Multihoming | vários IPs por endpoint, uma só porta; destino primário e heartbeats | robustez: muda de IP em caso de falha e evita a reconvergência de routing; não é balanceamento de carga |
| Handshake de 4 vias | INIT, INIT-ACK com cookie, COOKIE-ECHO, COOKIE-ACK | protege contra SYN flood e permite dados já no COOKIE-ECHO |

Aplicações que beneficiam: sinalização telefónica sobre IP (a razão de ter nascido), SIP, aplicações multimédia com vários fluxos (áudio, vídeo, texto) na mesma associação, transferência de vários objetos web ou ficheiros, e sistemas que precisam de alta disponibilidade com hosts de várias interfaces (wired e wireless, vários ISPs).

### Extras das fichas 25/26

As fichas de 25/26 têm três perguntas que não estavam nas de 22/23. O enunciado exato da AA4 (questões 2 a 4) não o tenho; os temas vêm do dossiê do teu repositório.

**AA2, questão 3: "O PIM-SM geralmente utiliza uma árvore partilhada e, para isso, uma rede overlay." É verdade?** Falso, por causa da overlay. Usar árvore partilhada por defeito é verdade, mas o PIM-SM é encaminhamento multicast ao nível de rede: o estado está nos routers e a árvore constrói-se com Joins de router em router. O que existe é um túnel unicast (Register) entre o router da fonte e o RP, que não é uma overlay aplicacional.

**AA4, SCTP vs TCP vs UDP (dos slides).**

| Característica | SCTP | TCP | UDP |
| --- | --- | --- | --- |
| Orientado à ligação | sim | sim | não |
| Transferência fiável | sim | sim | não |
| Entrega ordenada | sim | sim | não |
| Entrega não ordenada | sim | não | sim |
| Controlo de fluxo e de congestão | sim | sim | não |
| Preserva fronteiras de mensagens | sim | não | sim |
| Multistreaming | sim | não | não |
| Multihoming | sim | não | não |
| Proteção contra SYN flood | sim | não | não aplicável |
| Half-closed | não | sim | não aplicável |
| ACKs seletivos | sim | opcional | não |

**AA4, tempos de handshake e HTTP/1.1, 2 e 3 (conhecimento complementar do dossiê, não está nos slides).**

| Pilha | RTTs antes dos dados da aplicação |
| --- | --- |
| TCP | 1 |
| TCP + TLS 1.2 | 3 |
| TCP + TLS 1.3 | 2 |
| QUIC, ligação nova | 1 |
| QUIC, retoma com chave anterior | 0 |

|  | HTTP/1.1 | HTTP/2 | HTTP/3 |
| --- | --- | --- | --- |
| Transporte | TCP, várias ligações em paralelo | TCP, uma ligação | QUIC sobre UDP |
| Multiplexagem | não (pipelining pouco usado) | streams binários sobre um TCP | streams QUIC independentes |
| HOL blocking | no HTTP e no TCP | persiste no TCP | eliminado entre streams |
| Segurança | TLS opcional | TLS na prática obrigatório nos browsers | TLS 1.3 integrado |
| Cabeçalhos | texto | HPACK | QPACK |

Desvantagem do HTTP/3: o UDP pode ser bloqueado ou limitado por firewalls, usa mais CPU e as ferramentas são menos maduras.

## Folha de bolso: números e regras para decorar

| Tema | O que decorar |
| --- | --- |
| Distribuição C/S | D = max{N·F/us, F/dmin}; não depende de ui |
| Distribuição P2P | D = max{F/us, F/dmin, N·F/(us+Σui)}; nunca pior que C/S |
| Unidades da ficha 1 | dados: 1 kbit = 1024 bits; débitos: 1 kbps = 1000 bit/s |
| PCM | amostras/s × bits por amostra (telefone 8000 × 8 = 64 kbps; CD 1,411 Mbps) |
| Volume | débito × tempo ÷ 8 = bytes |
| Atraso inicial de buffering | bits até o playout ÷ débito de chegada |
| VoIP | menos de 150 ms bom, mais de 300 ms mau; chunk de 20 ms = 160 bytes a 64 kbps; perdas toleráveis 1 a 10 % |
| Playout | fixo: t + q; adaptativo: ti + di + K·vi, só no início do talk spurt |
| FEC simples | n+1 chunks, overhead 1/n, recupera 1 perda em n+1 |
| RTP | corre sobre UDP; cabeçalho de 12 bytes; payload type 7 bits, nº de sequência 16, timestamp 32, SSRC 32; timestamp = instante de amostragem; sem QoS nem garantia de entrega |
| Payload types | 0 PCM µ-law 64 kbps; 3 GSM 13 kbps; 7 LPC 2,4 kbps; 26 Motion JPEG; 31 H.261; 33 MPEG-2 |
| RTCP | porta RTP + 1; 5 % da largura de banda, 75 % receptores e 25 % emissor; SR, RR e SD |
| SIP | porta 5060; pedidos REGISTER, INVITE, ACK, CANCEL, BYE, OPTIONS, SUBSCRIBE, NOTIFY; 606 Not Acceptable; SDP no corpo |
| SCTP | handshake de 4 vias (INIT, INIT-ACK, COOKIE-ECHO, COOKIE-ACK); até 64k streams; CRC32; multihoming para redundância; uma porta por endpoint |
| QUIC | sobre UDP, TLS integrado, base do HTTP/3, sem HOL entre streams, migração de caminho |
| IGMP | host para router da LAN (MLD em IPv6); v2 traz Leave e querier; v3 filtra fontes |
| PIM-SM | opt-in, partilhada por defeito, RP, Join (\*,G), Register, soft-state |
| PIM-DM | opt-out, inunda e poda, source-based, Prune (S,G), Graft com Graft-Ack, estado por fonte |
| Fluxo de desenho em SM | IGMP Report → Join (\*,G) para o RP → o Join pára no primeiro router já na árvore → Prune quando ninguém a jusante quer |
| Fluxo de desenho em DM | inunda com RPF → Prune → Graft ao entrar (propaga até ao primeiro router que ainda recebe) → Prune ao sair |
