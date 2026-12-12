# ESR – Guia de estudo para o teste (respostas prontas)

Versão revista a 11/12/2026. Teste: segunda-feira 14/12/2026, 17:00–20:00. A versão anterior está em `ESR Guia de estudo (v1 original).md`.

Esta revisão foi confrontada com os originais do cofre (`ESR/`): os 4 PDFs de slides (cap. 2, Multicast, cap. 9, SIP-RTP-SCTP-QUIC), as fichas de autoavaliação 22/23 e 25/26 e o relato do teste. As referências do tipo [Mcast 24] indicam o número do slide.

## 0. O que mudou nesta revisão

| # | Correção ou acrescento | Onde |
| --- | --- | --- |
| 1 | Flooding do PIM-DM: R3 também envia para R4, e R4 também reenvia para R3; os dois descartam por RPF e fazem prune dessa interface. O guia antigo dizia "R3 → (R2 e R5)" e depois contradizia-se | 3.5 |
| 2 | Saída de um recetor: em IGMPv2 há Leave Group, depois o router envia Group-Specific Query e só depois envia o Prune. O guia antigo saltava a Query | 3.4, 3.5, 3.6 |
| 3 | Nova variante **opt-in com árvores por fonte (S,G)**, desenhada para as duas fontes. O relato fala em "(S,\*) ou (S,X)" e o PIM-SM também suporta árvores por fonte [Mcast 23] | 3.6 |
| 4 | V/F de cálculo "aumentar ui reduz o tempo" e "aumentar us reduz o tempo": como afirmações absolutas são **F**. Antes estavam como V | 2.4 |
| 5 | Os tempos de handshake e a pilha HTTP/1.1, 2 e 3 **estão nos slides** [SIP-QUIC 70, 72, 76]. O guia antigo dizia que não. Acrescentei os valores de retoma (TLS 1.2: 2 RTT; TLS 1.3: 1 RTT; QUIC: 0 RTT) | 5, AA4 |
| 6 | O enunciado exato da AA4 Q2, Q3 e Q4 está no PDF 25/26. Agora todas as perguntas aparecem com o enunciado completo e a resposta completa | 5 |
| 7 | Exemplo SIP entre domínios: nos slides é jim@umass.edu → keith@poly.edu, redirecionado para keith@eurecom.fr [cap. 9]. A versão upenn/nyu vem do resumo de 2022. É o mesmo mecanismo | 5, SIP Q3 |
| 8 | SIP: os slides falam em 4 entidades lógicas (user agent, redirect, proxy, registrar), mais o location service; o SIP corre sobre TCP, UDP, DCCP, SCTP… | 4, 5 |
| 9 | Categoria "streaming ao vivo": o guia antigo dizia que usa RTP/RTCP e SIP, o que é enganador. O SIP é sinalização de sessões conversacionais | 5, AA3 |
| 10 | Volume da AA3 em MB: acrescentei a variante com 1 MB = 2²⁰ bytes | 2.5 |
| 11 | Streaming sobre UDP: o slide diz que o atraso de playout é curto, 1–2 s [cap. 9 9-15] | 4, 5 |
| 12 | VoIP: o slide diz < 150 ms bom e > 300 ms mau (o dossiê do repositório dizia 400 ms, o que está errado para estes slides) | 6 |
| 13 | Tabela SCTP/TCP/UDP completa, copiada do slide [SIP-QUIC 66] | 5, AA4 |
| 14 | V/F do Skype passou a "incerto": os slides listam clientes, supernós (com overlay) **e** servidor de login | 4, 7 |

## 1. O que sai no teste e como usar este guia

O que mais pesa são o desenho de multicast e as contas de distribuição (C/S vs P2P). Os dois têm método fixo e tornam-se mecânicos depois de treinados duas ou três vezes.

| Bloco do teste | O que costuma sair | Onde está |
| --- | --- | --- |
| Contas C/S vs P2P + V/F | Tempos mínimos de distribuição; V/F sobre o bottleneck, o upload dos clientes, P2P vs C/S | Secção 2 |
| Multicast: desenho + V/F | Dois servidores para o mesmo grupo; 3 alíneas (C1 entra, C5 entra, C1 sai); mensagens trocadas + árvore final | Secção 3 |
| V/F de conceitos | Portas TCP/UDP, Skype, BitTorrent, FEC/piggyback/interleaving, RTP/RTCP, SIP, SCTP | Secção 4 |
| Desenvolvimento (escolher 1 de 2) | DASH vs HTTP simples; motivações do SCTP e do QUIC (e as das fichas 1 a 4) | Secção 5 |

Nos V/F, cada resposta errada desconta meia certa. O ganho esperado de responder é p × 1 − (1 − p) × 0,5, que é positivo a partir de p = 1/3. Responde sempre que tiveres mais de 1/3 de confiança.

O relato do teste é de memória de um aluno ("não me lembro bem das perguntas"). Por isso, além da resposta, dou sempre a regra geral, para o caso de o enunciado ser ligeiramente diferente.

## 2. Cálculos resolvidos

### 2.1 Fórmulas (Kurose, cap. 2)

```latex
D_{CS} \ge \max\left\{ \frac{N\,F}{u_s},\ \frac{F}{d_{min}} \right\}
```

```latex
D_{P2P} \ge \max\left\{ \frac{F}{u_s},\ \frac{F}{d_{min}},\ \frac{N\,F}{u_s + \sum_i u_i} \right\}
```

- **N·F/us** (só C/S): o servidor tem de enviar N cópias pelo seu upload.
- **F/us** (só P2P): o servidor tem de enviar pelo menos uma cópia completa, porque mais ninguém tem o ficheiro.
- **F/dmin** (C/S e P2P): o cliente com menor download tem de receber os F bits.
- **N·F/(us + Σui)** (só P2P): no total entregam-se N·F bits, e a capacidade total de upload é a do servidor mais a de todos os peers.

Método em 4 passos:

1. Converter tudo para bits e bit/s. Na ficha, 1 kbit de dados = 1024 bits e 1 kbps = 1000 bit/s.
2. Calcular cada termo.
3. O tempo mínimo é o maior termo.
4. Dizer qual é o bottleneck: upload do servidor, download do cliente mais lento ou upload agregado.

### 2.2 Ficha 1, questão 3, versão 22/23 (us = 1 Gbps, di = 100 Mbps, ui = 1, 5 e 10 Mbps)

F = 4 Gbit = 4 × 1024³ = 4 294 967 296 bits; us = 10⁹ bit/s; dmin = 10⁸ bit/s.

- F/us = 4,29 s
- F/dmin = 42,95 s
- C/S com N = 100: N·F/us = 429,50 s > 42,95 s, logo D = 429,50 s.
- P2P com N = 100 e ui = 5 Mbps: N·F/(us + N·ui) = 4,295×10¹¹ / 1,5×10⁹ = 286,33 s, maior que 4,29 s e que 42,95 s, logo D = 286,33 s.

| N | C/S (qualquer ui) | P2P, ui = 1 Mbps | P2P, ui = 5 Mbps | P2P, ui = 10 Mbps |
| --- | --- | --- | --- | --- |
| 10 | 42,95 s | 42,95 s | 42,95 s | 42,95 s |
| 100 | 429,50 s | 390,45 s | 286,33 s | 214,75 s |
| 1000 | 4294,97 s | 2147,48 s | 715,83 s | 390,45 s |

Com N = 10, o termo do conjunto dá 42,52, 40,90 e 39,05 s, menos que F/dmin = 42,95 s. Manda o download do cliente mais lento, e C/S e P2P empatam. Em C/S, com N = 10, N·F/us = F/dmin = 42,95 s: os dois termos coincidem.

Se o enunciado usar 1 Gbit = 10⁹ bits (F = 4×10⁹):

- C/S: 40, 400 e 4000 s;
- P2P com N = 100: 363,64, 266,67 e 200 s;
- P2P com N = 1000: 2000, 666,67 e 363,64 s;
- N = 10: 40 s em todos os casos.

### 2.3 Ficha 1, questão 3, versão 25/26 (us = 2 Gbps, di = 200 Mbps, ui = 2, 10 e 20 Mbps)

Os débitos são o dobro dos da versão 22/23, por isso os tempos são exatamente metade. F/us = 2,15 s e F/dmin = 21,47 s.

| N | C/S (qualquer ui) | P2P, ui = 2 Mbps | P2P, ui = 10 Mbps | P2P, ui = 20 Mbps |
| --- | --- | --- | --- | --- |
| 10 | 21,47 s | 21,47 s | 21,47 s | 21,47 s |
| 100 | 214,75 s | 195,23 s | 143,17 s | 107,37 s |
| 1000 | 2147,48 s | 1073,74 s | 357,91 s | 195,23 s |

Com N = 10, o termo do conjunto dá 21,26, 20,45 e 19,52 s, menos que F/dmin: os dois modelos empatam.

Conclusões para escrever:

- Em C/S o tempo cresce linearmente com N (bottleneck = upload do servidor) e não depende de ui.
- Em P2P cada peer novo traz capacidade de upload. O tempo cresce muito mais devagar e diminui com ui maior (self-scalability).
- Com N pequeno, o limite é o download do cliente mais lento e os dois modelos empatam.
- P2P nunca é pior que C/S. Só é estritamente melhor quando, em C/S, N·F/us ultrapassa F/dmin (com N > 1 e Σui > 0).

### 2.4 V/F desta pergunta (formato do relato)

| Afirmação | Resposta | Porquê |
| --- | --- | --- |
| "Qualquer que seja o débito dos clientes, o ficheiro demora no mínimo X s (o servidor é o bottleneck)" | V se X ≤ F/us (P2P) ou X ≤ N·F/us (C/S) | F/us é limite inferior nos dois modelos e não depende dos clientes. Em C/S também N·F/us. Confirma o X com as tuas contas |
| Em C/S o upload dos clientes afeta o tempo de distribuição | F | ui não aparece em D_CS |
| Em P2P o tempo é sempre menor que em C/S | F | é menor **ou igual**: empata quando F/dmin domina, ou com N = 1 |
| Em P2P, aumentar ui reduz sempre o tempo | F (depende) | só reduz enquanto N·F/(us+Σui) for o termo maior; se dominar F/dmin ou F/us, não muda |
| Em C/S, aumentar us reduz sempre o tempo | F (depende) | só reduz enquanto N·F/us for o maior |
| Em C/S, aumentar dmin reduz o tempo | depende | só se F/dmin for o termo maior |
| Em C/S o tempo cresce linearmente com N | V | para N suficientemente grande, D = N·F/us |
| Em P2P o tempo cresce linearmente com N | F | o numerador e o denominador crescem com N; o termo tende para F/ui |

### 2.5 Contas de multimédia (ficha 3 e slides)

| Pergunta | Conta | Resultado |
| --- | --- | --- |
| Volume de 1 h de vídeo a 4 Mbps (Monstro) | 4×10⁶ × 3600 = 14,4×10⁹ bit; ÷ 8 | 1,8×10⁹ B = **1800 MB** (ou 1716,6 MB se 1 MB = 2²⁰ B) |
| Volume de 1 h de áudio a 200 kbps (Bela) | 200×10³ × 3600 = 720×10⁶ bit; ÷ 8 | **90 MB** (ou 85,8 MB com 2²⁰); 20 vezes menos |
| Débito PCM: 16 000 amostras/s, 1024 níveis | 1024 = 2¹⁰ → 10 bit/amostra; 16 000 × 10 | **160 kbps** |
| Atraso inicial: servidor a 2 Mbps, playout após 8 Mbit | 8 Mbit ÷ 2 Mbps | **4 s** |
| Voz: chunk de 20 ms a 64 kbps | 64 000 × 0,02 ÷ 8 | **160 bytes** (160 amostras de 8 bits) |
| Voz com cabeçalhos RTP 12 + UDP 8 + IP 20 | (160 + 40) × 8 ÷ 0,02 | **80 kbps** na rede |
| Timestamp RTP, áudio a 8 kHz, chunks de 20 ms | 8000 × 0,02 | +160 por pacote |
| FEC simples com n chunks | envia n+1; overhead 1/n | n = 4 → +25 %; n = 10 → +10 %; recupera no máximo 1 perda em n+1 |
| RTCP: emissor a 2 Mbps | 5 % de 2 Mbps = 100 kbps; 25 % para o emissor, 75 % para os recetores | emissor 25 kbps; cada recetor 75/R kbps (R = 15 → 5 kbps) |

Outros débitos dos slides: telefone 8000 amostras/s × 8 bit = 64 kbps; CD 1,411 Mbps; MP3 96, 128 e 160 kbps; MPEG-1 1,5 Mbps; MPEG-2 (DVD) 3 a 6 Mbps; MPEG-4 64 kbps a 12 Mbps.

### 2.6 Playout adaptativo (VoIP)

```latex
d_i = (1-\alpha)\,d_{i-1} + \alpha\,(r_i - t_i)
```

```latex
v_i = (1-\beta)\,v_{i-1} + \beta\,\lvert r_i - t_i - d_i \rvert
```

```latex
\text{playout}_i = t_i + d_i + K\,v_i
```

- ti = timestamp (instante de envio);
- ri = instante de receção;
- di = estimativa do atraso médio (EWMA, como o RTT do TCP; α pequeno, por exemplo 0,1 [cap. 9 9-30]);
- vi = desvio médio do atraso.

di e vi calculam-se para todos os pacotes, mas só se usam no primeiro pacote de cada talk spurt; os restantes tocam de 20 em 20 ms. Um talk spurt novo deteta-se quando a diferença entre timestamps sucessivos é maior que 20 ms e os números de sequência não têm falhas.

Exemplo inventado: d(i−1) = 60 ms, v(i−1) = 10 ms, ri − ti = 80 ms, α = β = 0,1, K = 4.

- di = 0,9 × 60 + 0,1 × 80 = 62 ms
- vi = 0,9 × 10 + 0,1 × |80 − 62| = 10,8 ms
- playout = ti + 62 + 4 × 10,8 = ti + 105,2 ms

Playout fixo: o chunk com timestamp t toca em t + q. Se chegar depois de t + q, conta como perdido. Com q grande há menos perdas, mas pior interatividade.

## 3. Desenho de multicast: receita e exemplos completos

Primeiro descobre o protocolo pelas pistas do enunciado. Depois segue a receita de mensagens e desenha a árvore a partir do router adjacente à fonte (ou do RP). A topologia dos exemplos é inventada: decora o método, não os nomes dos routers.

### 3.1 Que protocolo é? Pistas do enunciado

| Pista no enunciado | Protocolo | Árvore | O que desenhas |
| --- | --- | --- | --- |
| "só encaminham depois de um pedido", RP / Rendezvous Point, (\*,G), sparse, poucos recetores espalhados | Opt-in, PIM-SM | partilhada (RPT), com raiz no RP, por defeito | IGMP Report; PIM Join (\*,G) até ao RP; dados da fonte encapsulados em unicast até ao RP; Prune ao sair |
| Opt-in sem RP, ou o recetor indica fonte e grupo (S,G), SSM | Opt-in com árvores por fonte (PIM-SM em SPT ou SSM) | uma árvore por fonte, com raiz no router adjacente à fonte | Join (S1,G) e Join (S2,G) até ao router de cada fonte; Prune (S,G) ao sair |
| "o tráfego chega a todos e quem não quer corta", flood, prune, graft, dense, (S,G) | Opt-out, PIM-DM | uma árvore por fonte | flooding com RPF; Prune (S,G); Graft (S,G) + Graft-Ack |

Notação: (\*,G) = qualquer fonte, grupo G → árvore partilhada. (S,G) = só a fonte S, grupo G → árvore por fonte. O relato escreve isto como "(S,\*) ou (S,X)".

### 3.2 O que os slides mostram e as regras que valem pontos

- **Raiz da árvore** = router adjacente à fonte (árvores por fonte) ou o RP (partilhada) [Mcast 10, 16]. No slide 17 a árvore tem raiz em R3 e "S2 envia diretamente para a raiz": a ligação fonte → primeiro router desenha-se como seta simples (rede de acesso), mas a árvore começa no router.
- **Partilhada**: no slide 20, os dados de S2 vão em unicast, tracejado, até ao core R1, que os converte em multicast. No slide 24: "Data sent from S1 is encapsulated as unicast data at R3 and sent to R1 where it is decapsulated". Desenha o caminho fonte → RP a tracejado, com o rótulo "unicast encapsulado (Register)".
- **Legenda dos slides**: setas vermelhas = PIM Join; vermelho tracejado = pedidos IGMP/MLD do host ao router; azul = dados multicast; vermelho tracejado no DM = Prune [Mcast 12–15]. Usa duas cores: uma para controlo, outra para dados.
- **Direção**: mensagens de controlo (Join, Prune, Graft) sobem (upstream, em direção à fonte ou ao RP, pela interface RPF); os dados descem.
- **Join**: pára no primeiro router que já está na árvore; só se acrescenta o ramo novo.
- **Prune**: só é enviado quando o router fica sem membros locais e sem routers a jusante interessados. Pára no primeiro router que ainda tem outro ramo interessado.
- **RPF**: um router só aceita dados pela interface que usaria para chegar à fonte (ou ao RP, em (\*,G)); o que chega por outra interface é descartado, o que evita duplicados e ciclos [Mcast 21].
- **Na LAN**: o host envia IGMP Report; um router da LAN é eleito DR (designated router) e é ele que entra no grupo [Mcast 24]. Para sair, em IGMPv2 o host envia Leave Group; o router (querier) envia uma Group-Specific Query e, se ninguém responder, remove o grupo. Em IGMPv1 não há Leave: o grupo expira por falta de Reports às Queries periódicas [Mcast 6–8].
- **Apresentação**: faz um esquema por alínea, com as mensagens numeradas, e no fim desenha a árvore resultante com uma cor por fonte.

### 3.3 Topologia dos exemplos

```
   S1           S2
   |            |
   R1           R2
   |\           |
   | \_________ R3 ---- R5 ---- C5
   |            |
   +----------- R4 ---- C1
```

- Ligações (custo 1 cada): R1–R3, R1–R4, R2–R3, R3–R4, R3–R5.
- S1 e S2 enviam para o mesmo grupo G.
- R4 serve a LAN de C1 e R5 a LAN de C5.
- Em PIM-SM o RP é R3.

**Tabela RPF** (interface de cada router para chegar a cada fonte ou ao RP). Faz sempre esta tabela primeiro no teste: é ela que diz para onde vai cada Join, Prune ou Graft.

| Router | → S1 | → S2 | → RP (R3) |
| --- | --- | --- | --- |
| R1 | (local) | R3 | R3 |
| R2 | R3 | (local) | R3 |
| R3 | R1 | R2 | (é o RP) |
| R4 | R1 (1 salto) | R3 | R3 |
| R5 | R3 | R3 | R3 |

S1 → R4 tem caminho direto (R1–R4, 1 salto). Pela árvore partilhada o caminho é R1–R3–R4 (2 saltos, mais o encapsulamento).

### 3.4 Exemplo PIM-SM (opt-in, árvore partilhada, RP = R3)

**Antes de haver recetores**: S1 e S2 enviam; R1 e R2 (DR das fontes) encapsulam os dados em mensagens Register, em unicast, até ao RP. Como o RP não tem ramos (\*,G), não entrega nada. Pela RFC 7761, o RP responde com Register-Stop; os slides não falam disto, por isso só o escrevas como extra.

**a) C1 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Report (G) | R4 (DR da LAN) passa a ter um membro de G |
| 2 | R4 → R3: PIM Join (\*,G) | enviado pela interface RPF para o RP; R4 cria estado (\*,G) |
| 3 | (em R3) | R3 cria estado (\*,G) com interface de saída para R4 |
| 4 | S1 → R1 → R3: dados encapsulados (Register, unicast); S2 → R2 → R3: idem | R3 desencapsula e envia em multicast nativo para R4, e R4 entrega a C1 |

Árvore: RPT R3 → R4 → C1. Os dados de S1 percorrem S1 → R1 ⇢ R3 → R4 → C1 (⇢ = unicast encapsulado); os de S2 percorrem S2 → R2 ⇢ R3 → R4 → C1.

**b) C5 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C5 → R5: IGMP Report (G) | R5 é o DR da LAN de C5 |
| 2 | R5 → R3: PIM Join (\*,G) | R3 já está na árvore (é a raiz): só acrescenta a interface para R5; o Join não sobe mais |

Árvore: R3 → R4 → C1 e R3 → R5 → C5. R3 replica os dados de S1 e de S2 para R4 e para R5. O ramo de C1 não muda.

**c) C1 sai**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Leave Group (IGMPv2) | em IGMPv1 não há Leave: o estado expira sem Reports |
| 2 | R4 → LAN: Group-Specific Query (G) | ninguém responde, logo já não há membros |
| 3 | R4 → R3: PIM Prune (\*,G) | R4 apaga o estado; R3 retira a interface para R4 |
| 4 | (em R3) | R3 mantém a interface para R5, porque C5 continua no grupo: o Prune não vai mais longe |

Árvore: R3 → R5 → C5.

Extras de PIM-SM:

- É soft-state: os Joins são reenviados periodicamente, senão o estado expira [Mcast 23].
- O PIM-SM também suporta árvores por fonte, "para evitar encapsulamento, otimizar o caminho e para SSM" [Mcast 23]. Exemplo: R4 pode enviar Join (S1,G) para R1 e passar a receber S1 pelo caminho direto R1 → R4.

### 3.5 Exemplo PIM-DM (opt-out, uma árvore por fonte, sem RP)

**Fase inicial com S1** (flooding + RPF + Prune):

1. S1 → R1. R1 faz flooding para R3 e para R4.
2. R3 recebe S1 de R1 (a interface RPF: aceita) e faz flooding para R2, R4 e R5.
3. R4 recebe S1 de R1 (RPF: aceita) e de R3 (não é a RPF: descarta e envia Prune (S1,G) a R3 por essa interface). R4 também faz flooding para R3, e R3 descarta pelo mesmo motivo e envia Prune (S1,G) a R4.
4. R2 e R5 não têm membros nem routers a jusante: enviam Prune (S1,G) a R3. R4 também não tem membros: envia Prune (S1,G) a R1.
5. R3 fica sem ninguém a jusante e envia Prune (S1,G) a R1.

Resultado: todas as interfaces ficam pruned para S1. Com S2 é igual: R2 → R3 → {R1, R4, R5}; R1 → R4; os Prunes sobem até R2.

**a) C1 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Report (G) | R4 quer voltar a receber G |
| 2 | R4 → R1: Graft (S1,G); R1 → R4: Graft-Ack | R1 é o RPF de R4 para S1; R1 volta a enviar S1 para R4 |
| 3 | R4 → R3: Graft (S2,G); R3 → R2: Graft (S2,G); Graft-Acks de volta | R3 também estava pruned para S2, por isso propaga o Graft até R2 |

Árvores: S1: R1 → R4 → C1. S2: R2 → R3 → R4 → C1.

**b) C5 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C5 → R5: IGMP Report (G) | R5 quer receber |
| 2 | R5 → R3: Graft (S1,G); R3 → R1: Graft (S1,G); Acks | R3 estava pruned para S1, por isso o Graft sobe até R1 |
| 3 | R5 → R3: Graft (S2,G); R3 → R5: Graft-Ack | R3 já recebe S2 (por causa de R4): só acrescenta a interface para R5 |

Árvores: S1: R1 → {R4 → C1; R3 → R5 → C5}. S2: R2 → R3 → {R4 → C1; R5 → C5}.

**c) C1 sai**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP Leave; R4 → LAN: Group-Specific Query, sem resposta | R4 fica sem membros |
| 2 | R4 → R1: Prune (S1,G); R4 → R3: Prune (S2,G) | R1 retira R4 e mantém R3 para S1; R3 retira R4 e mantém R5 para S2 |

Árvores: S1: R1 → R3 → R5 → C5. S2: R2 → R3 → R5 → C5.

Extras de PIM-DM [Mcast 28–30]:

- O estado de Prune tem timeout: os dados voltam a fazer flooding das zonas pruned, que voltam a fazer prune ou aceitam (Graft), se houver interesse.
- O Graft é confirmado por ACK explícito, o único caso no PIM.
- Todos os routers guardam estado (S,G) para todas as fontes, o que escala mal.

### 3.6 Variante opt-in com árvores por fonte (S,G): SSM ou PIM-SM em SPT

Usa-a se o enunciado for opt-in mas não indicar RP, ou se disser que o recetor escolhe a fonte. Há uma árvore por fonte, com raiz no router adjacente a essa fonte (R1 para S1, R2 para S2). Não há RP nem encapsulamento. Em SSM o host usa IGMPv3 para indicar as fontes (INCLUDE).

**a) C1 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C1 → R4: IGMP(v3) Report (G, fontes S1 e S2) | R4 quer (S1,G) e (S2,G) |
| 2 | R4 → R1: Join (S1,G) | R1 é a raiz da árvore de S1; acrescenta a interface para R4 |
| 3 | R4 → R3: Join (S2,G); R3 → R2: Join (S2,G) | R3 cria estado (S2,G) e passa o Join até à raiz R2 |

Árvores: S1: R1 → R4 → C1. S2: R2 → R3 → R4 → C1.

**b) C5 entra**

| Passo | Mensagem | O que acontece |
| --- | --- | --- |
| 1 | C5 → R5: IGMP Report | |
| 2 | R5 → R3: Join (S1,G); R3 → R1: Join (S1,G) | R3 não estava na árvore de S1, por isso o Join sobe até R1 |
| 3 | R5 → R3: Join (S2,G) | R3 já está na árvore de S2: acrescenta a interface para R5 e o Join pára |

Árvores: S1: R1 → {R4 → C1; R3 → R5 → C5}. S2: R2 → R3 → {R4 → C1; R5 → C5}.

**c) C1 sai**: IGMP Leave → Group-Specific Query, sem resposta → R4 → R1: Prune (S1,G) e R4 → R3: Prune (S2,G). Árvores: S1: R1 → R3 → R5 → C5. S2: R2 → R3 → R5 → C5.

Repara que as árvores finais são as mesmas do PIM-DM: são os caminhos mais curtos até cada fonte. Muda o modo de as construir (Join explícito vs flooding, Prune e Graft). Na partilhada (3.4) a árvore é outra: tudo passa pelo RP.

### 3.7 V/F típicos ligados a este desenho

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| Independentemente da árvore, o tempo até chegar ao cliente é sempre o mesmo | F | na partilhada os dados passam pelo RP (S1 → R1 ⇢ R3 → R4, 2 saltos, mais o encapsulamento); na por fonte vão direto (R1 → R4, 1 salto) |
| Se um cliente novo entra e já há um nó da árvore perto, o conteúdo chega-lhe em cerca de um RTT desse nó | V (provável; depende da formulação) | o Join sobe só até ao primeiro router já na árvore (meio RTT) e os dados descem logo (meio RTT); a árvore não é reconstruída |
| Quando um recetor entra, a árvore é reconstruída desde a raiz | F | só se acrescenta o ramo novo |
| Quando um recetor sai, o Prune vai sempre até à raiz | F | pára no primeiro router que tem outros interessados |
| PIM-DM precisa de RP | F | é opt-out e só usa árvores por fonte |
| Em PIM-DM os dados voltam a chegar a ramos já pruned | V | o estado de Prune expira |
| Em PIM-SM com árvore partilhada, uma fonte nova obriga a construir uma árvore nova | F | a árvore partilhada serve todas as fontes; a fonte nova só envia (Register) para o RP |
| Em árvores por fonte, uma fonte nova obriga a construir uma árvore nova | V | "new source at S1? → new source-based tree rooted at R1" [Mcast 17] |
| A árvore começa no servidor (fonte) | F | começa no router adjacente à fonte [Mcast 10, 16] |
| Os Graft do PIM-DM são confirmados | V | Graft-Ack, o único ACK explícito do PIM |

## 4. Verdadeiro/Falso

Primeiro vêm as afirmações lembradas do teste do ano passado, pela ordem do relato; depois, um banco por tema para treinar. Quando o relato é vago, digo de que palavra depende a resposta.

### 4.1 Do relato do teste

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| Dois processos podem usar a mesma porta se um usar UDP e o outro TCP | V | o socket é identificado por protocolo + IP + porta; TCP e UDP têm espaços de portas independentes (por exemplo, o DNS usa a porta 53 nos dois) |
| As entidades do Skype são supernós e clientes | **incerto** | os slides listam clientes (SC), supernós (SN) com overlay entre eles **e** um servidor de login centralizado [cap. 9 9-36]. Se a frase disser "apenas", ou pretender ser a lista completa, é F; se só disser que existem supernós e clientes, é V. Na dúvida, se a frase for exatamente "são supernós e clientes", eu marcava F, por faltar o servidor de login |
| No BitTorrent, ao conjunto de PCs chama-se trackers | F | o conjunto de peers que trocam chunks é o torrent; o tracker é o servidor que regista os peers |
| Enter deep é a melhor forma de escalar a transmissão de vídeo | F se disser "a melhor" ou "a única" | enter deep e bring home são as duas filosofias de CDN, com trade-offs: o enter deep fica perto dos utilizadores ("tentative single hop", Akamai), mas tem muitos servidores para gerir e manter |
| Um terminal SIP tem um user agent cliente (UAC) e um user agent servidor (UAS) | V | "User Agent: in every SIP end-station; UAC issues requests, UAS receives requests and responds" |
| Com piggyback de grau N recuperam-se até N−1 pacotes anteriores | depende | nos slides o pacote n leva cópias de baixa qualidade de n−1 (e na generalização também de n−2). Se cada pacote leva N cópias anteriores, recuperas N perdas consecutivas; se "grau N" contar o próprio chunk, são N−1. A recuperação é sempre em qualidade inferior |
| FEC simples com n chunks recupera até 2 perdas | F | envia n+1 chunks (o XOR dos n) e recupera no máximo 1 perda em n+1 |
| Com interleaving não existe overhead | V (provável) | o slide diz "no redundancy overhead, but increases latency and playout delay". Se a frase falar de atraso, é F |
| O timestamp RTP está ligado ao instante de amostragem e não ao instante de envio | V | "reflects the sampling instant of first octet in the RTP data packet" |
| Desvantagem do RTP: por cada stream multimédia é preciso criar uma sessão RTP | F | "each one is transmitted in a separate session **or** mixed in a single session" (MPEG mistura áudio e vídeo). As desvantagens reais: sem reserva de recursos, sem QoS, sem garantia de entrega |
| Quantos mais clientes RTP, mais tráfego RTCP gera cada um | F | o total cresce, mas cada participante reduz o seu ("each participant reduces RTCP traffic as the number of participants increases"): 75/R kbps |
| RTP e SIP funcionam diretamente sobre IP | F | o RTP vai em UDP (ou DCCP); o SIP corre sobre TCP, UDP, DCCP, SCTP… |
| SCTP: o multihoming serve para balanceamento de carga | F | "SCTP uses multihoming for redundancy, not for load balancing!"; os dados novos vão só para o destino primário |
| SCTP: o multistreaming evita o head-of-line blocking entre streams | V | até 64k streams ordenados e independentes numa associação |

### 4.2 Aplicação, P2P e CDN

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O endereço IP chega para identificar o processo de destino | F | é preciso IP + porta |
| Numa aplicação P2P não há processos cliente nem servidor | F | cada peer tem os dois |
| Em C/S os clientes comunicam diretamente entre si | F | só com o servidor, que está sempre ligado e tem IP permanente |
| O TCP garante débito mínimo e atraso máximo | F | dá fiabilidade, controlo de fluxo e de congestão; não dá garantias de tempo, débito nem segurança |
| O UDP faz controlo de congestão e de fluxo | F | não faz, nem tem ligação nem fiabilidade |
| O BitTorrent pede primeiro os chunks mais raros | V | rarest first |
| O BitTorrent envia aos 4 peers que lhe dão melhor débito, mais um unchoke otimista | V | tit-for-tat: reavalia o top 4 de 10 em 10 s e escolhe um peer aleatório de 30 em 30 s |
| Em P2P o servidor tem de enviar N cópias | F | só 1 cópia (F/us); os peers redistribuem |
| Um mega-server único escala bem para milhões de utilizadores | F | single point of failure, congestão, caminho longo, muitas cópias no mesmo link de saída |
| Bring home: poucos clusters grandes em POPs perto (mas não dentro) das redes de acesso | V | por exemplo a Limelight |

### 4.3 Streaming e vídeo

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| No DASH a inteligência está no cliente | V | decide quando pedir, a que taxa e a que servidor |
| No DASH o servidor divide o vídeo em chunks, cada um em várias taxas, e há um manifest file | V | o manifest dá os URLs dos chunks |
| Em streaming HTTP o servidor pode enviar sempre mais depressa que o consumo | F | com o buffer do cliente cheio, "the server send rate can be no higher than the video consumption rate" |
| HTTP/TCP passa mais facilmente pelas firewalls do que UDP | V | e dispensa um servidor de controlo dos media |
| Streaming sobre UDP envia a taxa constante, alheio à congestão, e precisa de RTP/RTCP e RTSP | V | atraso de playout curto, de 1–2 s; recuperação de erros na aplicação |
| Se a taxa de preenchimento x for menor que a de reprodução r, o buffer esvazia e o vídeo congela | V | |
| Maior atraso inicial de playout reduz o risco de starvation | V | mas o utilizador espera mais |
| A redundância espacial é dentro da imagem e a temporal entre imagens | V | |
| CBR varia a taxa de codificação e VBR é constante | F | é ao contrário |
| Em streaming HTTP, reposicionar o vídeo faz novo GET com byte-range | V | e o conteúdo já em buffer pode ser desperdiçado |

### 4.4 VoIP e Skype

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| Em VoIP, menos de 150 ms é bom e mais de 300 ms é mau | V | inclui atrasos da aplicação (pacotização, playout) e da rede [cap. 9 9-24] |
| Um pacote que chega depois de t + q conta como perdido | V | "a late packet is a lost packet" |
| q maior dá menos perdas e melhor interatividade | F | menos perdas, mas pior interatividade |
| O playout adaptativo ajusta o atraso no início de cada talk spurt | V | os silêncios são comprimidos ou alongados |
| Novo talk spurt: diferença de timestamps > 20 ms e números de sequência sem falhas | V | sem perdas basta olhar para os timestamps |
| ACK/NAK é a melhor forma de recuperar voz perdida | F | cada ACK/NAK custa cerca de 1 RTT; usa-se FEC |
| O FEC simples aumenta a largura de banda em 1/n | V | |
| O interleaving não tem redundância mas aumenta a latência | V | |
| No Skype, com Alice e Bob atrás de NAT, a chamada passa pelos supernós (relay) | V | cada um mantém uma ligação aberta ao seu SN |
| O Skype usa um protocolo aberto e normalizado | F | proprietário e cifrado (inferido por engenharia reversa) |

### 4.5 SIP, RTP e RTCP

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O SIP transporta o áudio e o vídeo da chamada | F | é só sinalização; os media vão por RTP ou outro protocolo |
| A porta SIP por omissão é 5060 | V | |
| O proxy usa pesquisas recursivas e o redirect server iterativas | V | como no DNS |
| O redirect server reencaminha o INVITE até ao destino | F | isso é o proxy; o redirect devolve 3xx com URIs alternativos |
| O registrar guarda no location service o mapa endereço SIP → IP atual | V | |
| 606 Not Acceptable: o Bob não tem o codec e a Alice reenvia o INVITE com outro | V | |
| O SDP vai no corpo da mensagem SIP | V | descreve media, IP, portas, payload types |
| O CANCEL termina uma chamada já estabelecida | F | termina um pedido pendente; para terminar usa-se BYE |
| O RTP garante entrega em tempo real e QoS | F | dá timestamp, número de sequência, tipo de payload e SSRC |
| O cabeçalho RTP vê-se nos routers intermédios | F | "RTP encapsulation is only seen at end-systems" |
| O canal RTCP usa a porta RTP + 1 | V | |
| Cabeçalho RTP: payload type 7 bits, nº de sequência 16, timestamp 32, SSRC 32; cabeçalho fixo de 12 bytes | V | |
| Se uma frame ocupa vários pacotes RTP, o timestamp mantém-se e o nº de sequência sobe | V | |
| O RTCP limita-se a 5 % da largura de banda da sessão (75 % recetores, 25 % emissor) | V | |
| O RTCP permite sincronizar áudio e vídeo | V | o Sender Report associa o timestamp RTP à hora (wall-clock) |
| A recuperação de perdas no RTP faz-se na camada de transporte | F | faz-se na aplicação |

### 4.6 SCTP e QUIC

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O SCTP preserva as fronteiras das mensagens e o TCP não | V | |
| O SCTP só faz entrega ordenada | F | também permite entrega não ordenada |
| O SCTP usa 3-way handshake como o TCP | F | 4-way handshake: INIT, INIT-ACK (com cookie), COOKIE-ECHO, COOKIE-ACK |
| O cookie do SCTP protege contra SYN flood | V | o servidor não guarda estado até o cookie voltar válido |
| Um endpoint SCTP tem vários IPs e várias portas | F | vários IPs, "one and only one port number" |
| O SCTP monitoriza os caminhos com heartbeats | V | e muda para outro IP se o primário falhar |
| O SCTP suporta half-closed connections | F | o TCP suporta; o SCTP não |
| O checksum do SCTP é CRC32 | V | |
| O QUIC corre sobre UDP, integra TLS e faz o seu próprio controlo de congestão | V | é a base do HTTP/3 |
| O QUIC elimina o HOL blocking entre streams, tem handshake mais rápido e migra de caminho | V | |
| Numa ligação nova, o QUIC precisa de 0 RTT antes de enviar dados | F | 1 RTT numa ligação nova; 0 RTT só na retoma |
| O HTTP/3 corre sobre TCP | F | corre sobre QUIC, sobre UDP |

### 4.7 Multicast (conceitos)

| Afirmação | Resp. | Porquê |
| --- | --- | --- |
| O IGMP é usado entre routers | F | é entre os hosts e o router da LAN (MLD em IPv6); entre routers usa-se PIM |
| O IGMPv2 traz Leave Group e eleição do querier; o v3 filtra fontes | V | |
| Para evitar respostas simultâneas, cada host espera um tempo aleatório antes do Report e cancela se outro responder | V | supressão de reports |
| O SSM exige árvores por fonte | V | |
| Por fonte: raiz no router adjacente à fonte, caminhos eficientes, má escalabilidade com muitas fontes | V | |
| Partilhada: join (\*,G), raiz no RP, caminhos ineficientes, melhor com muitas fontes | V | |
| O PIM-SM é opt-in e soft-state; o PIM-DM é opt-out | V | |
| O PIM-DM é indicado para domínios grandes com poucos recetores | F | serve domínios pequenos com recetores densos |
| No RPF, os pacotes que chegam por uma interface diferente da upstream são descartados | V | evita duplicados e ciclos |
| O PIM chama-se "independente" porque usa a tabela de qualquer protocolo unicast (MRIB) | V | |

## 5. Desenvolvimento: enunciado, resposta completa e pontos-chave

Cada pergunta tem três partes: **Enunciado** (o texto da ficha, ou do relato, no caso do teste), **Resposta** (para decorar e escrever) e **Pontos-chave** (para rever na véspera). As perguntas das fichas 25/26 são iguais às de 22/23, exceto a AA1 Q3 (números diferentes), a AA2 Q3 e a AA4 Q2–Q4, que são novas.

---

### T1. Pergunta do teste: DASH em vez de streaming HTTP simples

**Enunciado (do relato, aproximado).** "Vantagens de usar DASH em vez de só transmissão HTTP." O aluno não tem a certeza da formulação. A resposta abaixo serve também para a AA3, Streaming Q1.

**Resposta.**

O streaming de vídeo armazenado sobre HTTP pode fazer-se de duas formas: HTTP simples (progressivo, não adaptativo) e DASH (Dynamic Adaptive Streaming over HTTP).

*Streaming HTTP simples.* O vídeo é um único ficheiro, codificado a uma só taxa, guardado num servidor HTTP. O cliente pede-o com um HTTP GET, e o servidor envia-o à taxa máxima que o TCP permite. Do lado do cliente, os dados passam do buffer de receção do TCP para o buffer de reprodução da aplicação. Quando esse buffer atinge um limiar, começa a reprodução à taxa r. Problemas:

- A taxa de preenchimento x(t) varia com o controlo de congestão e as retransmissões do TCP (entrega ordenada). Se x(t) < r durante algum tempo, o buffer esvazia e o vídeo congela (starvation). Para o evitar, é preciso um atraso inicial de playout maior.
- Há uma só qualidade para todos. Um cliente com pouca largura de banda (rede móvel) congela; um cliente com muita largura de banda não aproveita a melhor qualidade.
- Quando o buffer do cliente está cheio, o servidor fica limitado à taxa de consumo do cliente. Se o utilizador reposicionar o vídeo, faz-se um novo GET com cabeçalho byte-range, e os dados que estavam no buffer são desperdiçados.

*DASH.*

- **Servidor**: divide o vídeo em chunks (segmentos de alguns segundos) e codifica cada chunk em várias taxas, ou qualidades, guardadas em ficheiros diferentes e replicadas em vários nós de uma CDN. Um manifest file (MPD) descreve as versões e dá o URL de cada chunk em cada taxa.
- **Cliente**: obtém primeiro o manifest. Depois mede periodicamente a largura de banda disponível entre o servidor e ele próprio, pede um chunk de cada vez (cada pedido é um HTTP GET normal) e escolhe, para cada chunk, a maior taxa sustentável com a largura de banda atual. Pode mudar de taxa ao longo do vídeo e pedir chunks a servidores diferentes.
- **Inteligência no cliente**: decide quando pedir um chunk (para que o buffer não esvazie nem transborde), que taxa pedir (mais qualidade quando há mais largura de banda) e a que servidor (perto do cliente ou com mais largura de banda disponível).

*Vantagens do DASH sobre o HTTP simples.*

1. **Adapta-se à rede**: quando a largura de banda desce, o chunk seguinte vem numa taxa mais baixa, em vez de o vídeo congelar. Há menos interrupções, e a qualidade média é melhor quando a rede o permite.
2. **Serve clientes heterogéneos** (telemóvel em 4G, portátil em Wi-Fi, TV em fibra) com o mesmo conteúdo: cada um recebe a qualidade que consegue sustentar.
3. **Escolhe o servidor**: o cliente pode ir buscar cada chunk ao nó da CDN mais próximo ou menos carregado, e mudar de nó se um deles piorar.
4. **Arranque e reposicionamento mais rápidos**: pode começar numa taxa baixa para encher o buffer depressa, e reposicionar o vídeo é pedir o chunk certo.
5. **Mantém as vantagens do HTTP/TCP**: passa por firewalls e NAT, aproveita caches HTTP e CDNs, não precisa de um servidor de controlo dos media (como o RTSP) e o servidor continua a ser um servidor web simples, sem estado por cliente. É por isso que se usa em grande escala (Netflix, YouTube; a Apple tem uma variante, o HLS).

*Desvantagens do DASH.* Mais armazenamento no servidor e na CDN, porque há várias versões de cada chunk. Mais processamento para codificar cada chunk várias vezes. Qualidade variável ao longo do vídeo, e o desempenho depende de o algoritmo de adaptação do cliente estimar bem a largura de banda. Continua a sofrer da variação do TCP, embora a absorva melhor.

**Conclusão.** O HTTP simples é fácil, mas é uma solução de "uma qualidade para todos", que congela quando a rede piora. O DASH mantém a simplicidade e a escalabilidade do HTTP e acrescenta adaptação da taxa por chunk, decidida pelo cliente. É hoje a solução dominante.

**Pontos-chave.**

- HTTP simples: um ficheiro, uma taxa, GET; x(t) varia com o TCP; se x < r, o vídeo congela; reposicionar = GET com byte-range.
- DASH: chunks × várias taxas, manifest com URLs, réplicas na CDN.
- Cliente: mede a largura de banda, pede chunk a chunk, escolhe a taxa máxima sustentável; decide quando, que taxa e que servidor.
- Vantagens: adaptação (menos congelamentos), clientes heterogéneos, escolha do servidor na CDN, HTTP passa firewalls, caches, servidor simples.
- Custos: armazenamento e codificação múltiplos, qualidade variável.

---

### T2. Pergunta do teste: motivações do QUIC e do SCTP

**Enunciado (do relato).** "Falar das motivações para os protocolos QUIC e SCTP." É também a AA4, "Novas opções protocolares", Q1a: "Apesar do TCP ser dos protocolos de transporte mais usado na Internet, apresenta características que podem ser um inconveniente para certas aplicações. a. Explique a motivação subjacente ao aparecimento de protocolos como o SCTP e o QUIC."

**Resposta.**

O TCP é o transporte mais usado na Internet porque oferece transferência fiável, ordenada, orientada à ligação, com controlo de fluxo e de congestão. Mas algumas das suas características são inconvenientes para certas aplicações, e foram essas limitações que motivaram o SCTP e, mais tarde, o QUIC.

*Limitações do TCP:*

1. **Fiabilidade e ordem estrita juntas (head-of-line blocking).** O TCP entrega um único byte stream em ordem estrita. Se um segmento se perde, todos os dados recebidos depois ficam retidos no buffer até à retransmissão, mesmo que pertençam a mensagens independentes. Há aplicações que precisam de fiabilidade sem ordem, ou só de ordem parcial. Para elas, este bloqueio é atraso desnecessário.
2. **Orientação ao byte-stream.** O TCP não preserva as fronteiras das mensagens. A aplicação tem de marcar onde começa e acaba cada mensagem e usar o push para garantir que uma mensagem completa é transmitida a tempo.
3. **Sem multihoming.** Uma ligação TCP liga um só endereço IP a um só endereço IP. Se essa interface ou esse caminho falhar, a ligação cai. Isto dificulta a alta disponibilidade em hosts com várias interfaces ou vários ISPs.
4. **Vulnerável a ataques DoS.** O 3-way handshake obriga o servidor a reservar estado ao receber o SYN. Um atacante pode enviar muitos SYN e deixar ligações semiabertas (SYN flooding), esgotando os recursos do servidor.
5. **Ligação lenta a estabelecer** (motivação sobretudo do QUIC). Antes de enviar dados é preciso o handshake TCP (1 RTT) e depois o handshake TLS (mais 1 a 2 RTT). Numa página web com muitos objetos e ligações curtas, este atraso pesa muito.
6. **Ligação presa ao caminho** (QUIC). A ligação TCP é identificada pelo par (IP, porta) de cada lado. Se o cliente mudar de rede (de Wi-Fi para 4G), o IP muda e a ligação perde-se.
7. **Evolução difícil.** O TCP está no kernel dos sistemas operativos, e os middleboxes da rede inspecionam os seus cabeçalhos. Mudar o TCP demora anos a chegar a toda a gente.

*SCTP.* Em 1998 o IETF criou o grupo SIGTRAN para transportar de forma fiável a sinalização telefónica (SS7) sobre IP. Durante esse trabalho, o head-of-line blocking e a falta de multihoming do TCP causaram atrasos inaceitáveis na sinalização de chamadas. Daí nasceu o SCTP (RFC 4960, 2007), um novo protocolo de transporte diretamente sobre IP, que "procura melhorar o desempenho e a robustez do transporte face ao TCP". Para cada limitação tem uma solução:

- **multistreaming** (até 64k streams independentes numa associação; uma perda só bloqueia o seu stream) e entrega ordenada ou não ordenada, contra o HOL blocking;
- **orientação à mensagem** (preserva as fronteiras), contra o byte-stream;
- **multihoming** (vários IPs por endpoint, com caminho primário e heartbeats), para redundância;
- **4-way handshake com cookie** (INIT, INIT-ACK com cookie, COOKIE-ECHO, COOKIE-ACK), contra o SYN flooding.

*QUIC.* Foi proposto por Jim Roskind na Google em 2012, integrado no Chromium e normalizado no IETF (RFC 9000, 2021). É a base do HTTP/3 (RFC 9114, 2022). A motivação é "entregar e mostrar depressa" o conteúdo web, resolvendo os mesmos defeitos do TCP, com uma motivação parecida com a do SCTP:

- **eliminar o HOL blocking** e **multiplexar vários streams independentes** na mesma ligação (uma perda num stream não atrasa os outros);
- **ligações mais rápidas**: o handshake junta a negociação de transporte e a criptográfica; numa ligação nova bastam 1 RTT (contra 2–3 RTT do TCP+TLS) e na retoma 0 RTT;
- **mais segurança**: TLS 1.3 integrado e obrigatório; quase todo o cabeçalho vai cifrado;
- **migração de caminho**: a ligação não fica presa a um caminho de rede; o cliente pode passar de Wi-Fi para 4G sem perder a ligação;
- **corre sobre UDP, em espaço de utilizador**: implementa ele próprio a fiabilidade, o controlo de congestão e o controlo de fluxo por créditos. Assim passa pelos middleboxes que só conhecem TCP e UDP e pode evoluir sem mudar os kernels.

*Comparação.* SCTP e QUIC procuram o mesmo: fiabilidade sem o bloqueio e as limitações do TCP. A diferença está no caminho. O SCTP é um protocolo novo diretamente sobre IP, por isso muitas firewalls e NATs não o deixam passar e a adoção na Internet pública ficou limitada (é usado em redes de operadores, na sinalização e no WebRTC sobre DTLS). O QUIC aprendeu com isso: corre sobre UDP, que passa em todo o lado, e foi adotado em massa pelos browsers.

**Pontos-chave.**

- Problemas do TCP: HOL blocking (fiabilidade + ordem estrita), byte-stream sem fronteiras, sem multihoming, SYN flood, handshake TCP+TLS lento, ligação presa ao IP, ossificação.
- SCTP: SIGTRAN, 1998, sinalização telefónica; RFC 4960. Multistreaming, mensagens, multihoming, 4-way handshake com cookie.
- QUIC: Google 2012, RFC 9000 (2021), base do HTTP/3. Sem HOL, streams, 1 RTT (0 na retoma), TLS 1.3 integrado, migração de caminho, sobre UDP em espaço de utilizador.
- Diferença: o SCTP vem sobre IP (bloqueado por middleboxes); o QUIC vem sobre UDP (passa em todo o lado).

---

### AA1 Q1: cliente-servidor vs peer-to-peer

**Enunciado.** "As aplicações em rede assentam normalmente em paradigmas cliente-servidor ou peer-to-peer. a. Explique em que se diferenciam ambos os modelos, salientando o papel das principais entidades envolvidas. b. Enuncie vantagens e desvantagens de cada paradigma e casos de aplicação."

**Resposta.**

*a) Diferenças e entidades.*

No **modelo cliente-servidor** há dois papéis fixos:

- **Servidor**: um host sempre ligado, com endereço IP permanente e conhecido, que espera pedidos e fornece o serviço. Para escalar usam-se centros de dados (farms de servidores).
- **Clientes**: comunicam com o servidor, iniciam os pedidos, podem estar ligados de forma intermitente e ter IP dinâmico. **Não comunicam diretamente entre si**: toda a comunicação passa pelo servidor.

Exemplo: no HTTP, o browser (cliente) pede páginas ao servidor web.

No **modelo peer-to-peer (P2P)** não há um servidor sempre ligado. Sistemas finais arbitrários (peers) comunicam diretamente entre si. Cada peer pede serviço a outros peers e presta serviço a outros peers: tem ao mesmo tempo um processo cliente e um processo servidor. Os peers ligam-se de forma intermitente e mudam de IP. Pode haver entidades auxiliares: no BitTorrent, o **tracker** regista os peers de um torrent e dá a lista a quem chega; no Skype há **supernós** e um **servidor de login**. Também há modelos híbridos.

A diferença essencial é onde estão os recursos. Em C/S a capacidade de servir está concentrada no servidor, e cada cliente novo é só mais procura. Em P2P cada peer novo traz procura e também capacidade (upload, armazenamento, processamento): é a **self-scalability**.

*b) Vantagens, desvantagens e casos de aplicação.*

| | Cliente-servidor | P2P |
| --- | --- | --- |
| Vantagens | Gestão simples e centralizada (dados, versões, atualizações); controlo de acessos e segurança num só ponto; desempenho previsível e garantido pelo fornecedor; clientes simples | Self-scalability: cada peer traz capacidade e o tempo de distribuição cresce muito mais devagar com N; não há custo de servidores nem de largura de banda centrais; sem single point of failure (mais robusto); aproveita recursos dos utilizadores |
| Desvantagens | O servidor é bottleneck e single point of failure; o custo de servidores, data centers e largura de banda cresce com os utilizadores; o tempo de distribuição cresce linearmente com N | Gestão complexa: peers intermitentes, IPs que mudam, churn; segurança e confiança difíceis (peers maliciosos, conteúdos falsos); desempenho dependente dos recursos dos peers (upload assimétrico das redes de acesso); peers egoístas (free-riding), daí os incentivos tit-for-tat; problemas com NAT e firewalls |
| Casos de aplicação | Web (HTTP), e-mail (SMTP/IMAP), banca online, comércio eletrónico, DNS, bases de dados, jogos com servidor autoritativo, streaming com CDN (Netflix) | Partilha e distribuição de ficheiros grandes (BitTorrent, distribuição de atualizações e de ISOs), VoIP (Skype na arquitetura original), streaming P2P ao vivo, criptomoedas (blockchain) |

Conclusão: C/S é preferível quando é preciso controlo, segurança e qualidade garantida; P2P é preferível quando é preciso distribuir muito conteúdo a muitos utilizadores com baixo custo e boa escalabilidade.

**Pontos-chave.**

- C/S: servidor sempre ligado, IP fixo, data centers; clientes intermitentes, IP dinâmico, não falam entre si.
- P2P: sem servidor permanente; cada peer é cliente e servidor; intermitente; self-scalable.
- C/S: + gestão, segurança, previsibilidade; − bottleneck, single point of failure, custo, cresce com N.
- P2P: + escalabilidade, custo, robustez; − gestão, segurança, dependência dos peers, NAT, free-riding.
- Exemplos: Web, e-mail, banca vs BitTorrent, Skype original, blockchain.

---

### AA1 Q2: requisitos das aplicações

**Enunciado.** "A Tabela 1 identifica tipos de aplicações amplamente usadas na Internet. Essas aplicações ou serviços apresentam diferente sensibilidade ao comportamento e desempenho da rede em si. Para cada tipo de aplicação (ou serviço), identifique qualitativamente os seus requisitos em termos de débito (throughput) necessário, atraso e suas variações (time sensitive) e perda de dados (loss sensitive). Dê exemplo concreto de aplicações da sua preferência que encaixem em cada tipo. Complemente a resposta quantificando os parâmetros em análise." Tipos da tabela: Web browsing; Multimedia streaming; IP Telephony (VoIP); File transfer/sharing; Interactive Games; Video Conferencing.

**Resposta.**

Os valores de referência vêm do Kurose (cap. 2, tabela de requisitos; cap. 9, VoIP e codificações):

| Tipo | Débito | Atraso e jitter | Perda de dados | Aplicações |
| --- | --- | --- | --- | --- |
| Web browsing | Elástico: usa o que houver; mais débito só torna o carregamento mais rápido | Pouco sensível; é interativo, mas toleram-se tempos de resposta de 1–2 s; o jitter é irrelevante | Não tolera perdas (uma página ou imagem corrompida não serve); usa TCP | Chrome, Firefox (HTTP/HTTPS) |
| Multimedia streaming (armazenado) | Não elástico: tem de ser pelo menos a taxa de codificação; áudio de kbps a 1 Mbps (MP3 96–160 kbps), vídeo de 10 kbps a 5 Mbps (MPEG-1 1,5 Mbps, MPEG-2 3–6 Mbps, MPEG-4 até 12 Mbps) | Sensível, mas o buffer do cliente absorve o jitter: aceita alguns segundos de atraso inicial | Tolera alguma perda (o DASH sobre TCP recupera-a; sobre UDP esconde-se) | YouTube, Netflix, Spotify |
| IP Telephony (VoIP) | Baixo e constante: 64 kbps (PCM, G.711) ou até 5,3 kbps (G.723.1), mais cabeçalhos (cerca de 80 kbps com 20 ms por pacote) | Muito sensível: atraso fim-a-fim < 150 ms bom, > 300 ms mau; o jitter compensa-se com playout fixo ou adaptativo | Tolera 1 % a 10 %, conforme o codec e o esconder de perdas (FEC, interleaving) | WhatsApp, Skype, Teams (chamadas de voz) |
| File transfer/sharing | Elástico: quanto mais, melhor | Insensível ao atraso e ao jitter | Não tolera nenhuma perda (o ficheiro tem de chegar íntegro) | FTP/SFTP, Google Drive, BitTorrent |
| Interactive Games | Baixo: poucos kbps (mensagens de estado pequenas e frequentes) | Muito sensível: dezenas de ms; jitter alto prejudica a jogabilidade (lag) | Tolera alguma perda (o estado seguinte corrige o anterior), mas perdas de eventos críticos são más | Counter-Strike, League of Legends, Fortnite |
| Video Conferencing | Áudio de kbps a 1 Mbps + vídeo de 10 kbps a 5 Mbps por participante; muitas vezes adaptável | Muito sensível (conversacional), como o VoIP: < 150 ms bom, > 300 ms mau | Tolera alguma perda; usa RTP sobre UDP com FEC e adaptação | Zoom, Microsoft Teams, Google Meet |

Conclusão: as aplicações elásticas e sem tolerância a perdas (web, ficheiros) usam TCP. As aplicações multimédia toleram perdas mas são sensíveis ao tempo e precisam de um débito mínimo. As conversacionais (VoIP, videoconferência, jogos) são as mais exigentes no atraso e usam normalmente UDP (com RTP), porque o TCP não dá garantias de atraso nem de débito.

**Pontos-chave.**

- Elásticas e sem perdas: web, ficheiros (TCP).
- Streaming: débito ≥ taxa de codificação; atraso de segundos absorvido pelo buffer; tolera perdas.
- VoIP: 64 kbps (5,3 kbps G.723.1); < 150 ms bom, > 300 ms mau; 1–10 % de perdas.
- Jogos: poucos kbps; dezenas de ms; tolera alguma perda.
- Videoconferência: áudio até 1 Mbps + vídeo 10 kbps–5 Mbps; conversacional.

---

### AA1 Q3: tempo mínimo de distribuição (resposta como no teste)

**Enunciado (25/26).** "Considere a topologia da Figura 1 onde será distribuído um ficheiro de tamanho 4 Gbits entre N nodos (hosts). Assuma que os débitos de download e upload do nodo i são respetivamente di e ui. Assuma ainda que: (i) os hosts estão dedicados à distribuição do ficheiro, i.e. não realizam outras tarefas; e (ii) o núcleo da rede (core) não apresenta qualquer estrangulamento (bottleneck) em termos de largura de banda, i.e., qualquer eventual limitação existe nas redes de acesso dos vários ni. Sabendo que o servidor tem um débito de upload us=2Gbps, e que di=200Mbps, calcule, justificando, o tempo mínimo de distribuição de F pelos N nodos quando N=10, N=100 e N=1000, e para débitos de upload ui de: a) 2Mbps; b) 10Mbps e c) 20Mbps, usando os modelos de distribuição: (i) cliente-servidor e (ii) peer-to-peer. Apresente os resultados numa tabela comparativa, bem como o processo de cálculo. Que conclusões pode tirar? Note que: 1kbits de dados a transmitir são 1024 bits e um débito de 1kbps são 1000 bits por segundo." Em 22/23: us = 1 Gbps, di = 100 Mbps, ui = 1, 5 e 10 Mbps.

**Resposta (25/26).**

*Dados.* F = 4 Gbit = 4 × 1024³ = 4 294 967 296 bits. us = 2 × 10⁹ bit/s. di = dmin = 200 × 10⁶ bit/s. ui ∈ {2, 10, 20} × 10⁶ bit/s.

*Modelo cliente-servidor.* O servidor tem de enviar N cópias, logo precisa de pelo menos N·F/us. O cliente mais lento tem de receber F, logo precisa de pelo menos F/dmin. Assim, D_CS = max{N·F/us, F/dmin}.

- F/dmin = 4 294 967 296 / 2×10⁸ = 21,47 s
- N = 10: N·F/us = 21,47 s → D_CS = 21,47 s (os dois termos coincidem)
- N = 100: N·F/us = 214,75 s → D_CS = 214,75 s
- N = 1000: N·F/us = 2147,48 s → D_CS = 2147,48 s

*Modelo P2P.* O servidor tem de enviar pelo menos uma cópia (F/us). O cliente mais lento tem de receber F (F/dmin). O sistema tem de entregar N·F bits, com capacidade total de upload us + N·ui. Assim, D_P2P = max{F/us, F/dmin, N·F/(us + N·ui)}.

- F/us = 2,15 s e F/dmin = 21,47 s.
- N·F/(us + N·ui):
  - N = 10: 21,26 / 20,45 / 19,52 s, todos menores que 21,47 → D = 21,47 s;
  - N = 100: 195,23 / 143,17 / 107,37 s;
  - N = 1000: 1073,74 / 357,91 / 195,23 s.

*Tabela.*

| N | C/S (qualquer ui) | P2P ui = 2 Mbps | P2P ui = 10 Mbps | P2P ui = 20 Mbps |
| --- | --- | --- | --- | --- |
| 10 | 21,47 s | 21,47 s | 21,47 s | 21,47 s |
| 100 | 214,75 s | 195,23 s | 143,17 s | 107,37 s |
| 1000 | 2147,48 s | 1073,74 s | 357,91 s | 195,23 s |

(Em 22/23 todos os valores são o dobro: 42,95; 429,50; 4294,97; P2P N = 100: 390,45 / 286,33 / 214,75; N = 1000: 2147,48 / 715,83 / 390,45.)

*Conclusões.*

1. Em C/S o tempo cresce linearmente com N, porque o bottleneck é o upload do servidor. O upload dos clientes não tem influência.
2. Em P2P o tempo cresce muito mais devagar, porque cada peer novo também contribui com upload (self-scalability). Quanto maior ui, menor o tempo: com N = 1000, passa de 1073,74 s para 195,23 s.
3. Para N pequeno (N = 10), o fator limitante é o download do cliente mais lento (F/dmin), e os dois modelos dão o mesmo tempo. O P2P nunca é pior que o C/S, mas só é estritamente melhor quando o upload do servidor passa a ser o bottleneck.
4. Para N muito grande, o tempo P2P tende para F/ui (o upload de cada peer), enquanto o C/S cresce sem limite.

**Pontos-chave.**

- D_CS = max{NF/us, F/dmin}; D_P2P = max{F/us, F/dmin, NF/(us+Σui)}.
- F = 4×1024³ bits; débitos em potências de 10.
- N = 10: empate (21,47 s); N = 100 e N = 1000: P2P muito melhor, e melhor ainda com ui maior.
- C/S linear em N e independente de ui; P2P self-scalable.

---

### AA2 Q1: árvores de distribuição por fonte ativa vs partilhadas

**Enunciado.** "O serviço multicast, seja a nível aplicacional ou a nível de rede, assenta em infraestruturas virtuais de entrega, designadas por árvores de distribuição. Tipicamente estas árvores podem ser: (i) construídas por fonte ativa ou (ii) partilhadas. a. Explique em que se diferenciam ambos os modelos, salientando o papel das principais entidades envolvidas. b. Explique o processo de construção das árvores do tipo (i) e do tipo (ii). c. Enuncie vantagens e desvantagens de cada modelo em termos de desempenho."

**Resposta.**

O multicast envia uma única cópia dos dados a um grupo de recetores identificado por um endereço de grupo (classe D, 224.0.0.0/4). Os nós da rede só duplicam os pacotes onde a árvore se ramifica. Os hosts anunciam o interesse ao router da sua LAN por IGMP (IPv4) ou MLD (IPv6). Os routers trocam informação entre si com um protocolo de encaminhamento multicast (por exemplo PIM) e constroem uma árvore de distribuição.

*a) Diferença e entidades.*

- **Árvores por fonte ativa (source-based)**: cada fonte que envia para o grupo tem a sua própria árvore, separada das outras, com raiz no router adjacente à fonte. Com duas fontes para o mesmo grupo há duas árvores. Um router que quer receber tem de indicar a fonte e o grupo: envia uma mensagem (S,G) ao router a montante (upstream). O SSM (Source-Specific Multicast) exige este tipo de árvore.
- **Árvores partilhadas (shared)**: uma única árvore serve todas as fontes do grupo, com raiz num ponto escolhido, o Rendezvous Point (RP) no PIM (ou core). O RP é pré-configurado ou eleito. Um router que quer receber não indica a fonte: envia uma mensagem (\*,G) em direção ao RP. É preciso um mecanismo para levar os dados das fontes até ao RP.

Entidades:

- **fontes**, que enviam para o endereço do grupo sem conhecer os membros;
- **router adjacente à fonte**, que é a raiz na árvore por fonte e, na partilhada, encapsula os dados para o RP;
- **routers multicast intermédios**, que guardam estado (S,G) ou (\*,G), com interface de entrada (RPF) e interfaces de saída, e replicam os pacotes;
- **RP**, só na partilhada: raiz e ponto de encontro entre fontes e recetores;
- **router designado (DR)** de cada LAN, que recebe os IGMP Reports dos hosts e entra no grupo em nome deles;
- **recetores** (hosts membros do grupo).

*b) Construção.*

- **Por fonte**:
  - **Opt-in (explicit join**; por exemplo PIM-SM em modo SPT, SSM): o host envia IGMP Report ao DR. O DR determina, pelo RPF (consulta à MRIB, a tabela de encaminhamento que o PIM usa), a interface e o router a montante em direção à fonte S, e envia Join (S,G). Cada router no caminho cria estado (S,G) e repete o Join para montante, até chegar a um router que já está na árvore ou ao router adjacente à fonte. Os dados descem pelo caminho inverso.
  - **Opt-out (flood & prune**; por exemplo PIM-DM): a árvore constrói-se ao contrário. Os dados da fonte são enviados em flooding por toda a rede, com verificação RPF em cada router (só se aceitam pacotes que chegam pela interface mais próxima da fonte). Os routers sem recetores interessados enviam Prune (S,G) para montante e deixam de receber. Se aparecer um recetor numa zona pruned, envia-se Graft (S,G), confirmado com Graft-Ack. O estado de Prune expira e o flooding repete-se.
- **Partilhada (PIM-SM)**: o host envia IGMP Report ao DR, e o DR envia Join (\*,G) hop-by-hop em direção ao RP (pela interface RPF para o RP). Cada router cria estado (\*,G), e forma-se a RPT (RP Tree), com raiz no RP. Do lado das fontes, o router adjacente à fonte encapsula cada pacote em unicast (mensagem Register) e envia-o ao RP. O RP desencapsula e envia o pacote pela árvore partilhada (árvore unidirecional). O estado é soft-state: os Joins repetem-se periodicamente.

*c) Desempenho.*

| | Por fonte (S,G) | Partilhada (\*,G) |
| --- | --- | --- |
| Vantagens | Caminhos de dados eficientes: os mais curtos entre a fonte e cada recetor, logo menor atraso; sem encapsulamento; tráfego distribuído por caminhos diferentes; sem single point of failure | Um só estado por grupo, independentemente do número de fontes; boa escalabilidade com muitas fontes, sobretudo de baixo débito; um recetor novo não precisa de conhecer as fontes |
| Desvantagens | Estado por fonte e por grupo em todos os routers da árvore; má escalabilidade com muitas fontes; os recetores têm de conhecer as fontes (SSM) | Caminhos ineficientes (tudo passa pelo RP, mais atraso, mais saltos); concentração de tráfego no RP (bottleneck e single point of failure); encapsulamento e desencapsulamento entre a fonte e o RP; é preciso escolher ou configurar o RP |

Por isso o PIM-SM usa a partilhada por defeito e pode mudar para árvores por fonte "para evitar o encapsulamento, otimizar o caminho e para SSM".

**Pontos-chave.**

- Por fonte: uma árvore por fonte, raiz no router adjacente à fonte, (S,G); construção por Join (S,G) via RPF ou por flood & prune.
- Partilhada: uma árvore para todas as fontes, raiz no RP, (\*,G); Join (\*,G) até ao RP; fontes → RP encapsulado em unicast (Register).
- Entidades: fonte, router da fonte, routers com estado, RP, DR, recetores (IGMP).
- Por fonte: caminhos ótimos vs muito estado. Partilhada: pouco estado e boa com muitas fontes vs caminhos maus, RP bottleneck, encapsulamento.

---

### AA2 Q2: porque há PIM-SM e PIM-DM

**Enunciado.** "O protocolo PIM (Protocol Independent Multicast) permite criar suporte para encaminhamento multicast ao nível de rede. Por que razão o protocolo PIM contempla (e implementa) dois modos de operação distintos, o PIM-SM (Sparse Mode) e o PIM-DM (Dense Mode)? Dê exemplos práticos em que se justifica a utilização de uma ou outra versão do protocolo."

**Resposta.**

O PIM chama-se "independente do protocolo" porque não tem o seu próprio algoritmo de encaminhamento unicast: usa a tabela de qualquer protocolo unicast (OSPF, RIP, BGP, rotas estáticas), através da MRIB, para fazer o RPF. Tem dois modos porque os membros de um grupo podem estar distribuídos de formas muito diferentes, e nenhum método de construção da árvore é eficiente nos dois casos:

- quando quase todas as sub-redes têm recetores (distribuição **densa**), é mais barato enviar para todos e cortar as poucas exceções;
- quando os recetores são poucos e estão espalhados por uma rede grande (distribuição **esparsa**), fazer flooding da rede desperdiça largura de banda e estado em quase todos os routers, e é melhor só enviar para quem pede.

**PIM-DM (Dense Mode)**:

- protocolo **opt-out** (broadcast/flood & prune), que usa **só árvores por fonte**;
- assume que a maioria das redes do domínio quer receber;
- faz flooding dos dados com verificação RPF, e os routers sem interessados enviam Prune (S,G);
- o estado de Prune expira e o flooding repete-se;
- um recetor novo numa zona pruned provoca um Graft (S,G), confirmado com ACK.

Vantagens: eficiente quando os recetores são densos; simples, sem RP para configurar; os dados chegam logo a quem os quer. Desvantagens: todos os routers guardam estado por fonte para todas as fontes do domínio; o flooding periódico desperdiça largura de banda; não escala em domínios grandes ou onde a maioria não quer receber. Os slides dizem que é usado sobretudo em domínios pequenos.

**PIM-SM (Sparse Mode)**:

- protocolo **opt-in**: só encaminha tráfego depois de um router a jusante o pedir (Join);
- usa por defeito uma **árvore partilhada** com raiz num RP, e também suporta árvores por fonte (para evitar o encapsulamento, otimizar caminhos e para SSM);
- é **soft-state** (Joins periódicos).

Vantagens: escala bem; não gasta largura de banda nem estado onde não há recetores; independente do unicast; suporta ASM e SSM. Desvantagens: exige configurar ou eleger o RP; precisa de encapsulamento e desencapsulamento entre a fonte e o RP; os caminhos pela árvore partilhada podem ser mais longos.

*Exemplos práticos.*

- **PIM-DM**:
  - a rede de um campus ou de uma empresa pequena onde quase todos os pisos recebem o mesmo canal de TV interno ou o mesmo vídeo de formação;
  - a rede de um hotel ou de um hospital com IPTV em todos os quartos;
  - uma sala de trading em que todos os postos recebem as mesmas cotações em tempo real;
  - um laboratório onde todas as máquinas recebem a mesma imagem de sistema por multicast.
- **PIM-SM**:
  - a rede de um operador (ISP) que distribui IPTV a clientes espalhados pelo país, cada um a ver canais diferentes;
  - uma videoconferência ou um webinar entre algumas filiais de uma empresa ligadas por WAN;
  - a distribuição de dados de mercado ou de atualizações a alguns sites remotos;
  - com SSM, a difusão de um canal com fonte conhecida (por exemplo a emissão de uma televisão).

**Pontos-chave.**

- O PIM é "independente" porque usa a tabela unicast existente (MRIB/RPF).
- Dois modos porque a densidade dos recetores muda o método mais eficiente.
- DM: opt-out, flood & prune, só árvores por fonte, Graft com ACK, sem RP, estado em todos os routers, domínios pequenos e densos.
- SM: opt-in, Join explícito, partilhada com RP por defeito (+ árvores por fonte, SSM), soft-state, escala, recetores esparsos.
- Exemplos: campus, hotel, trading (DM) vs IPTV de operador, WAN, webinars (SM).

---

### AA2 Q3 (só 25/26): o PIM-SM usa uma rede overlay?

**Enunciado.** "O protocolo PIM-SM (Protocol Independent Multicast Sparse mode) geralmente utiliza uma árvore partilhada (shared tree) para criar suporte para encaminhamento multicast ao nível de rede e para isto utiliza uma rede overlay. Esta afirmação é verdadeira? Responda e justifique a sua resposta."

**Resposta.**

A afirmação é **falsa**. A primeira parte está certa: o PIM-SM usa por defeito uma árvore partilhada com raiz num Rendezvous Point. A segunda parte está errada: o PIM-SM não utiliza uma rede overlay.

Uma rede overlay é uma rede lógica construída **ao nível aplicacional**, por cima da rede IP. Os nós são hosts ou servidores (não routers), ligados por ligações lógicas que são caminhos unicast da rede subjacente (a underlay), e o encaminhamento e a replicação dos dados são feitos por software aplicacional. Exemplos: multicast aplicacional, redes P2P, a overlay de supernós do Skype, ou o serviço OTT do TP2.

O PIM-SM é um protocolo de **encaminhamento multicast ao nível de rede**:

- a árvore é formada pelos próprios **routers**, que guardam estado (\*,G) ou (S,G) com interfaces de entrada e saída;
- a árvore constrói-se com mensagens PIM Join (\*,G) enviadas hop-by-hop, router a router, em direção ao RP, seguindo as rotas unicast (RPF);
- a replicação dos pacotes é feita pelos routers no plano de dados IP, uma cópia por ligação.

O que pode ter levado à confusão é o troço **entre a fonte e o RP**: o router adjacente à fonte encapsula os pacotes multicast em mensagens Register, enviadas em **unicast** até ao RP, que as desencapsula. É um túnel unicast pontual, usado só até a árvore partilhada (ou uma árvore por fonte até ao RP) estar estabelecida; não é uma rede overlay. Além disso, o PIM-SM pode abandonar esse encapsulamento passando para árvores por fonte.

Conclusão: "árvore partilhada" é verdadeiro; "overlay" é falso. O PIM-SM funciona dentro da camada de rede, nos routers, sem overlay.

**Pontos-chave.**

- Falso por causa da overlay.
- Overlay = rede lógica aplicacional sobre a underlay (hosts + ligações unicast lógicas).
- PIM-SM = nível de rede: estado nos routers, Joins hop-by-hop, replicação no IP.
- Só o troço fonte → RP vai encapsulado em unicast (Register): é um túnel, não uma overlay.

---

### AA3, Áudio e Vídeo Q1: Monstro e Bela

**Enunciado.** "Assuma que o Monstro está a assistir a um vídeo codificado a 4 Mbps e a Bela a ouvir um áudio codificado a 200 kbps e que ambas as sessões têm a duração de uma hora. Compare as sessões em termos do volume de dados transferido (em MBytes), e sensibilidade a atrasos e perdas."

**Resposta.**

*Volume.*

- Vídeo: 4 × 10⁶ bit/s × 3600 s = 14,4 × 10⁹ bits; ÷ 8 = 1,8 × 10⁹ bytes = **1800 MB** (1716,6 MB se 1 MB = 2²⁰ bytes).
- Áudio: 200 × 10³ bit/s × 3600 s = 720 × 10⁶ bits; ÷ 8 = 90 × 10⁶ bytes = **90 MB** (85,8 MB com 2²⁰).
- A sessão do Monstro transfere **20 vezes mais dados** (4 Mbps / 200 kbps = 20).

*Sensibilidade a atrasos.* Assumo que as duas sessões são streaming de conteúdo armazenado (o enunciado não fala de conversação). As duas são contínuas: cada frame ou amostra tem de estar disponível no instante de reprodução. Por isso são sensíveis ao jitter, mas o buffer de reprodução do cliente absorve-o. Toleram um atraso inicial de alguns segundos, ao contrário da voz conversacional, que exige menos de 150 ms. Como o vídeo precisa de um débito 20 vezes maior, está muito mais exposto a quedas de largura de banda: se a taxa média de chegada descer abaixo de 4 Mbps, o buffer esvazia e a imagem congela. O áudio, mais leve, raramente esgota a largura de banda.

*Sensibilidade a perdas.* As duas toleram alguma perda (podem esconder-se ou recuperar-se, e o TCP retransmite no streaming HTTP). Diferenças:

- No **vídeo** comprimido, que explora a redundância temporal (frames codificadas como diferenças em relação a outras), uma perda num frame de referência propaga-se aos frames seguintes até ao próximo frame completo. Uma pequena perda pode estragar vários frames.
- No **áudio**, uma perda é um pequeno "buraco" de alguns ms, que se esconde com interpolação ou repetição. Mas o ouvido humano deteta cortes e ruídos com facilidade: o utilizador tolera pior uma falha de som do que uma imagem pior.

Conclusão: o vídeo consome muito mais recursos e é mais vulnerável a quedas de débito e à propagação de erros. O áudio é muito mais leve, mas as falhas notam-se bastante. Ambos dependem do buffer para absorver atrasos e jitter.

**Pontos-chave.**

- 1800 MB vs 90 MB (20×); volume = débito × tempo ÷ 8.
- Streaming armazenado: atraso inicial de segundos aceitável; jitter absorvido pelo buffer.
- Vídeo: precisa de ≥ 4 Mbps sustentados, senão congela; perdas propagam-se (redundância temporal).
- Áudio: leve; perdas curtas escondem-se, mas os cortes são muito percetíveis.

---

### AA3, Áudio e Vídeo Q2: dois tipos de redundância no vídeo

**Enunciado.** "Existem dois tipos de redundância em vídeo. Descreva-os e discuta como podem ser explorados para obter uma compactação eficiente do vídeo. Qual o custo/benefício do processo de compactação?"

**Resposta.**

Um vídeo é uma sequência de imagens mostradas a taxa constante (por exemplo 24 ou 30 imagens/s), e cada imagem é uma matriz de pixels. Sem compressão o débito seria enorme. Os codificadores exploram dois tipos de redundância:

1. **Redundância espacial (dentro da imagem)**: pixels vizinhos têm muitas vezes valores iguais ou parecidos (um céu azul, uma parede). Em vez de enviar N valores iguais, envia-se o valor da cor e o número de repetições (N). Mais em geral, codifica-se a imagem por blocos e descartam-se os detalhes que o olho não nota.
2. **Redundância temporal (entre imagens consecutivas)**: duas frames seguidas são quase iguais (o fundo não muda, só alguns objetos se mexem). Em vez de enviar a frame i+1 completa, envia-se apenas a diferença em relação à frame i (com compensação de movimento). Só periodicamente se envia uma frame completa (de referência).

Explorando as duas, os codificadores reduzem muito o débito: MPEG-1 cerca de 1,5 Mbps (CD-ROM), MPEG-2 3 a 6 Mbps (DVD), MPEG-4 de 64 kbps a 12 Mbps (Internet). A taxa pode ser:

- **CBR** (constant bit rate): taxa de codificação fixa;
- **VBR** (variable bit rate): taxa que varia com a quantidade de mudança espacial e temporal. Cenas estáticas comprimem muito, cenas de ação comprimem pouco.

*Custo/benefício.*

- **Benefícios**:
  - redução enorme do volume e do débito, o que torna viável o streaming na Internet e em redes móveis;
  - menos armazenamento nos servidores e nas CDNs;
  - mais utilizadores com a mesma largura de banda;
  - permite gerar várias versões a taxas diferentes (DASH).
- **Custos**:
  - processamento (CPU e energia) para codificar e descodificar, e atraso de codificação (relevante no tempo real);
  - na compressão com perdas, alguma perda de qualidade (artefactos);
  - dependência entre frames: uma perda ou erro numa frame de referência propaga-se às frames seguintes, o que torna o vídeo mais sensível a perdas de pacotes;
  - em VBR, tráfego em rajadas, mais difícil de gerir na rede e nos buffers.

**Pontos-chave.**

- Espacial: dentro da frame (cor + nº de repetições).
- Temporal: entre frames (enviar só as diferenças).
- Resultado: MPEG-1 1,5 Mbps; MPEG-2 3–6; MPEG-4 64 kbps–12 Mbps; CBR vs VBR.
- Benefício: menos débito e armazenamento.
- Custo: CPU e atraso de codificação, perda de qualidade, propagação de erros, rajadas (VBR).

---

### AA3, Áudio e Vídeo Q3: débito PCM

**Enunciado.** "Suponha que um sinal de áudio analógico é amostrado 16000 vezes por segundo e cada amostra é quantizada num de 1024 níveis. Qual seria a taxa de bits resultante do sinal áudio digital PCM?"

**Resposta.** Para representar 1024 níveis são precisos log₂ 1024 = 10 bits por amostra (2¹⁰ = 1024). Taxa PCM = amostras/s × bits/amostra = 16 000 × 10 = **160 000 bit/s = 160 kbps**. Comparação: o telefone usa 8000 amostras/s × 8 bits = 64 kbps; o CD usa 44 100 amostras/s × 16 bits × 2 canais ≈ 1,411 Mbps.

**Pontos-chave.** bits por amostra = log₂(níveis); débito = amostras/s × bits; 160 kbps.

---

### AA3, Áudio e Vídeo Q4: três categorias de aplicações multimédia

**Enunciado.** "As aplicações multimédia podem ser classificadas em três categorias principais. Identifique e descreva cada categoria. Dê exemplos concretos de aplicações ou serviços em cada categoria."

**Resposta.**

1. **Streaming de áudio e vídeo armazenado.** O conteúdo já está gravado e guardado num servidor (ou numa CDN). "Streaming" significa que a reprodução começa antes de o ficheiro ter sido todo descarregado. Como está armazenado, o servidor pode transmitir mais depressa do que o conteúdo é reproduzido, o que implica guardar dados num buffer no cliente. Requisitos: reprodução contínua depois de começar, apesar do jitter; interatividade (pausa, avanço, reposicionamento); tolera um atraso inicial de alguns segundos. Usa sobretudo HTTP/DASH sobre TCP, com CDNs. Exemplos: YouTube, Netflix, Hulu, Spotify, podcasts.
2. **Voz e vídeo conversacional sobre IP.** Comunicação interativa em tempo real entre pessoas (telefone ou videoconferência pela Internet). A natureza interativa da conversa limita muito o atraso tolerado: menos de 150 ms é bom, mais de 300 ms é mau. Tolera algumas perdas (1 a 10 %). Usa tipicamente RTP/RTCP sobre UDP para os media, e um protocolo de sinalização (SIP) para estabelecer e gerir a sessão. Exemplos: Skype, Zoom, Viber, WhatsApp, Teams.
3. **Streaming de áudio e vídeo ao vivo.** Como na rádio ou na televisão, mas pela Internet: o conteúdo é gerado e transmitido no momento, sem ficheiro guardado de antemão, e não se pode avançar além do "agora". Normalmente há muitos recetores em simultâneo do mesmo conteúdo, por isso usa-se distribuição escalável (CDN, multicast ou P2P). O atraso tolerado é maior que na conversação (da ordem de alguns segundos, até ~10 s), mas a reprodução tem de ser contínua e acompanhar o direto. Exemplos: um jogo de futebol em direto, a RTP Play em direto, Twitch, uma conferência transmitida em direto.

**Pontos-chave.**

- Armazenado: começa antes de acabar o download, envio mais rápido do que a reprodução, buffer, segundos de atraso; YouTube, Netflix.
- Conversacional: interativo, < 150 ms, tolera perdas, RTP + SIP; Skype, Zoom, WhatsApp.
- Ao vivo: gerado em tempo real, muitos recetores (CDN, multicast, P2P), segundos de atraso; futebol em direto, Twitch.

---

### AA3, Vídeo Streaming Q1: duas soluções sobre HTTP e comparação

**Enunciado.** "Atualmente os serviços de streaming de vídeo são dos mais representativos a nível global, tanto em número de utilizadores como de tráfego gerado. a. Identifique e descreva duas soluções protocolares para o suporte do serviço de vídeo streaming sobre HTTP. b. Compare essas soluções em termos de desempenho."

**Resposta.**

*a) As duas soluções.*

1. **Streaming HTTP simples (progressivo, não adaptativo).**
   - O vídeo é um ficheiro normal num servidor HTTP, codificado a uma só taxa. O cliente envia um HTTP GET e o servidor envia o ficheiro à taxa máxima que o TCP permite.
   - No cliente, os bytes passam do buffer de receção TCP para o buffer de reprodução. Quando o buffer atinge um limiar (o atraso inicial de playout), começa a reprodução à taxa r, enquanto os dados continuam a chegar à taxa variável x(t).
   - Quando o buffer de reprodução está cheio, o TCP deixa de ter espaço e o servidor abranda: a taxa de envio fica limitada à de consumo.
   - Para reposicionar o vídeo, o cliente envia um novo GET com o cabeçalho byte-range. Os dados já em buffer, se o salto for para a frente, são desperdiçados.
   - Não precisa de um servidor de controlo dos media.
2. **DASH (Dynamic Adaptive Streaming over HTTP)**:
   - **Servidor**: o vídeo é dividido em chunks, e cada chunk é codificado em várias taxas e guardado em ficheiros diferentes, replicados em nós de uma CDN. Um manifest file dá o URL de cada chunk em cada taxa.
   - **Cliente**: obtém o manifest, mede periodicamente a largura de banda até ao servidor e pede um chunk de cada vez, com GETs normais. Escolhe a taxa máxima sustentável e pode mudar de taxa e de servidor ao longo do tempo.
   - A inteligência está no cliente: decide quando pedir (para evitar starvation e overflow do buffer), que taxa pedir e a que servidor.
   - A Apple usa uma solução equivalente, o HLS.

*b) Comparação de desempenho.*

| Critério | HTTP simples | DASH |
| --- | --- | --- |
| Adaptação à rede | Nenhuma: uma só taxa | Escolhe a taxa por chunk conforme a largura de banda medida |
| Quando a largura de banda desce | Se x(t) < r, o buffer esvazia e o vídeo congela | Baixa a qualidade do chunk seguinte e evita congelar |
| Quando sobe | Não aproveita (qualidade fixa) | Sobe a qualidade |
| Clientes heterogéneos | Mesma qualidade para todos: demasiado alta para uns, baixa para outros | Cada cliente recebe o que consegue sustentar |
| Atraso inicial | Precisa de um buffer maior para absorver a variação do TCP | Pode começar numa taxa baixa e arrancar mais depressa |
| Escolha do servidor | Um URL fixo | Cliente escolhe o nó de CDN por chunk |
| Reposicionamento | GET com byte-range; buffer desperdiçado | Pede o chunk certo |
| Servidor e rede | Servidor web simples; HTTP passa firewalls; caches | Igual (HTTP, firewalls, caches, CDN), sem estado por cliente |
| Custos | Menos armazenamento, uma só codificação | Várias versões de cada chunk (armazenamento, codificação); qualidade variável |

Conclusão: as duas herdam as vantagens do HTTP/TCP (atravessam firewalls e NAT, usam caches e CDNs, servidores simples, baixo custo em larga escala). O DASH tem melhor desempenho percebido (menos congelamentos e qualidade ajustada a cada cliente e a cada momento), à custa de mais armazenamento e de um cliente mais complexo.

**Pontos-chave.**

- HTTP simples: GET, uma taxa, taxa máxima do TCP, buffer, x(t) vs r, byte-range.
- DASH: chunks × taxas, manifest, cliente mede e escolhe a taxa e o servidor.
- Desempenho: DASH adapta-se (menos stalls, clientes heterogéneos, CDN); HTTP simples congela se x < r.
- Os dois: firewalls, caches, servidor simples. DASH: mais armazenamento.

---

### AA3, Vídeo Streaming Q2: inconvenientes do streaming sobre UDP

**Enunciado.** "Identifique e explique potenciais inconvenientes que podem afetar um serviço de vídeo streaming sobre UDP."

**Resposta.**

No streaming sobre UDP o servidor envia a uma taxa adequada ao cliente, muitas vezes constante e igual à taxa de codificação (que é também a de consumo). Como o UDP não tem controlo de congestão, essa taxa é independente do nível de congestão da rede. Usa-se um atraso de playout curto (1–2 s) só para absorver o jitter, e a recuperação de erros fica na aplicação. Precisa de RTP/RTCP (tipos de payload, numeração, timestamps, estatísticas) e de RTSP (controlo da sessão: play, pausa, reposicionamento). Os slides apontam três inconvenientes, e há um quarto que daí decorre:

1. **Sem adaptação à largura de banda.** Se a largura de banda disponível descer abaixo da taxa de codificação, há perda de pacotes e de frames, congelamento da imagem e má experiência. Cabe à aplicação adaptar-se (mudar de codec ou de taxa) com base no feedback do RTCP. Além disso, um fluxo UDP que ignora a congestão é injusto para os fluxos TCP que partilham a rede e pode agravar a congestão.
2. **Controlo adicional.** É preciso uma ligação RTSP separada, um servidor de controlo dos media, para as interações do cliente (pausa, retoma, reposicionamento). O servidor guarda estado por cliente, o que torna a arquitetura mais complexa e escala pior.
3. **Firewalls e NAT.** Muitos middleboxes bloqueiam ou limitam o tráfego UDP, e os clientes atrás deles não recebem o vídeo. O HTTP/TCP passa quase sempre.
4. **Mais difícil de implementar em larga escala.** Não aproveita a infraestrutura HTTP existente (servidores web, caches, CDNs). Como não há retransmissões, as perdas têm de ser escondidas ou corrigidas (FEC) pela aplicação, ou a qualidade sofre.

Por estas razões, o streaming de conteúdo armazenado migrou para HTTP/TCP (DASH).

**Pontos-chave.**

- Taxa constante, cega à congestão; buffer curto (1–2 s); RTP/RTCP + RTSP.
- 1) Largura de banda < taxa de codificação → congelamentos e perdas; a aplicação tem de se adaptar; injusto para o TCP.
- 2) Servidor e ligação RTSP de controlo; estado por cliente.
- 3) Firewalls e NAT bloqueiam UDP.
- 4) Escala pior; sem caches e CDN HTTP; perdas sem retransmissão.

---

### AA3, Vídeo Streaming Q3: atraso inicial

**Enunciado.** "Considere o modelo de vídeo streaming sobre HTTP (não adaptativo). Suponha que o servidor envia a uma taxa constante de 2Mbps e a reprodução começa quando forem recebidos 8Mbits. Nestas condições, qual é o atraso inicial expectável (buffering delay), ou seja, quando ocorrerá o playout?"

**Resposta.** O cliente só começa a reproduzir quando o buffer tiver 8 Mbit. Com o servidor a enviar à taxa constante de 2 Mbps (e assumindo que a rede entrega a essa taxa, sem contar com o atraso de propagação nem com o estabelecimento da ligação), o tempo para acumular 8 Mbit é 8 Mbit ÷ 2 Mbps = **4 s**. O playout começa 4 s depois de começar a receção. Se a taxa de reprodução for maior que 2 Mbps, o buffer acabará por esvaziar (x < r) e haverá congelamento. Um limiar maior atrasa o início, mas reduz o risco de starvation.

**Pontos-chave.** atraso inicial = dados no limiar ÷ taxa de chegada = 8/2 = 4 s; trade-off entre o atraso inicial e o risco de starvation.

---

### AA3, VoIP Q1: caracterização da voz sobre IP

**Enunciado.** "Caracterize o serviço de voz sobre IP em termos de qualidade e sensibilidade do serviço face a variações no desempenho da rede IP subjacente."

**Resposta.**

O VoIP é um serviço **conversacional**: tem de manter o carácter de conversa entre pessoas, por isso a qualidade depende sobretudo do atraso, do jitter e das perdas, mais do que do débito.

- **Atraso fim-a-fim**: inclui atrasos da aplicação (pacotização, codificação, playout) e da rede (processamento, filas, propagação). Menos de 150 ms é bom; mais de 300 ms é mau (atrasos maiores notam-se e prejudicam a interatividade: as pessoas falam ao mesmo tempo). O atraso máximo tolerável típico é 300 ms.
- **Débito**: baixo e constante durante os talk spurts. O áudio alterna entre períodos de fala (talk spurts) e silêncios. Durante a fala gera 64 kbps (PCM, 8000 amostras/s × 8 bits); nos silêncios não se geram pacotes. A aplicação junta o áudio em chunks de 20 ms (160 bytes a 8 kB/s), acrescenta um cabeçalho aplicacional (RTP) e envia um segmento UDP a cada 20 ms. Com cabeçalhos, cerca de 80 kbps na rede. Codecs com compressão reduzem muito o débito (por exemplo G.723.1 a 5,3 kbps).
- **Perdas**: o IP é best-effort, e há dois tipos:
  - **perda de rede**: o datagrama perde-se por congestão (buffer de um router cheio);
  - **perda por atraso**: o datagrama chega tarde demais para o seu instante de reprodução, e "um pacote atrasado é um pacote perdido".

  Conforme a codificação e as técnicas de esconder perdas, toleram-se taxas de perda entre 1 % e 10 %.
- **Jitter** (variação do atraso dos pacotes): as filas nos routers fazem com que pacotes gerados de 20 em 20 ms cheguem com espaçamentos diferentes. Se fossem reproduzidos à chegada, o som sairia distorcido. O recetor compensa com um **atraso de playout**:
  - **fixo**: o chunk com timestamp t toca em t + q, e os que chegam depois são descartados. Um q grande dá menos perdas mas pior interatividade; um q pequeno, o contrário;
  - **adaptativo**: estima o atraso médio dᵢ e o desvio vᵢ com médias móveis exponenciais e ajusta o playout no início de cada talk spurt, comprimindo ou alongando os silêncios: playoutᵢ = tᵢ + dᵢ + K·vᵢ.
- **Recuperação de perdas**: retransmitir (ACK/NAK) custa cerca de 1 RTT, demasiado para voz. Usa-se FEC (XOR, ou piggyback de uma stream de menor qualidade) ou interleaving.
- **Outros requisitos do serviço**: sinalização para iniciar a sessão (como o destinatário anuncia o IP, a porta e os codecs; daí o SIP) e serviços de valor acrescentado (reencaminhamento, gravação).

Conclusão: o VoIP precisa de pouco débito, tolera algumas perdas, mas é muito sensível ao atraso e ao jitter. Como o IP não dá garantias, a qualidade é obtida nos extremos: buffers de playout, FEC e codecs resistentes a perdas.

**Pontos-chave.**

- Conversacional: < 150 ms bom, > 300 ms mau (inclui aplicação + rede).
- Talk spurts a 64 kbps; chunks de 20 ms = 160 B; UDP de 20 em 20 ms; ~80 kbps com cabeçalhos.
- Perda de rede vs perda por atraso; tolera 1–10 %.
- Jitter → playout fixo (t + q) ou adaptativo (tᵢ + dᵢ + K·vᵢ no início do talk spurt).
- Recuperação: FEC e interleaving, não ACK/NAK (custa 1 RTT).

---

### AA3, VoIP Q2: um método de recuperação de perdas

**Enunciado.** "Explique um dos métodos estudados que permita ao recetor recuperar eventual perda de pacotes de voz."

**Resposta (método principal: FEC simples com XOR; alternativas no fim).**

O desafio é recuperar pacotes perdidos dado o pequeno atraso tolerável entre a transmissão e o playout. Retransmitir com ACK/NAK custa cerca de um RTT por pacote, normalmente demais para voz. A alternativa é **Forward Error Correction (FEC)**: o emissor envia bits redundantes suficientes para o recetor reconstruir as perdas sem retransmissão.

**FEC simples (paridade XOR):**

1. Para cada grupo de n chunks de áudio, o emissor cria um chunk redundante, que é o XOR bit a bit dos n chunks originais.
2. Envia os n + 1 chunks (n originais + 1 de paridade).
3. Se se perder no máximo um dos n + 1 chunks, o recetor reconstrói-o com o XOR dos que recebeu. Exemplo com n = 4: r = c1 ⊕ c2 ⊕ c3 ⊕ c4. Se c3 se perder, c3 = c1 ⊕ c2 ⊕ c4 ⊕ r.
4. Custos:
   - a largura de banda aumenta 1/n (n = 4 → +25 %; n = 10 → +10 %);
   - o atraso de playout aumenta, porque o recetor tem de esperar pelo grupo completo antes de poder reconstruir;
   - só recupera 1 perda por grupo: duas perdas no mesmo grupo são irrecuperáveis.
5. Trade-off: com n grande há menos overhead, mas mais atraso e mais probabilidade de duas perdas no mesmo grupo; com n pequeno, o contrário.

**Alternativas (para mencionar):**

- **FEC por piggyback de uma stream de menor qualidade**: cada pacote n leva o chunk n na qualidade nominal (por exemplo PCM a 64 kbps) e uma cópia do chunk n−1 em baixa qualidade (por exemplo GSM a 13 kbps). Se o pacote n−1 se perder, o recetor toca a versão de baixa qualidade que veio no pacote n. Recupera perdas não consecutivas com pouco débito extra e pouco atraso (só espera mais um pacote). Generaliza-se juntando também os chunks n−1 e n−2 em baixa qualidade, para tolerar perdas consecutivas.
- **Interleaving**: cada chunk de 20 ms é dividido em unidades mais pequenas (por exemplo quatro de 5 ms), e cada pacote leva unidades de chunks diferentes. Se um pacote se perder, cada chunk original perde só uma pequena parte (5 ms), que se esconde por interpolação. Não acrescenta redundância (sem overhead de débito), mas aumenta a latência e o atraso de playout, porque é preciso esperar por vários pacotes para remontar os chunks.

**Pontos-chave.**

- ACK/NAK = 1 RTT, demasiado lento, por isso FEC.
- XOR: n + 1 chunks; overhead 1/n; recupera 1 perda por grupo; mais atraso de playout.
- Piggyback: n + cópia de baixa qualidade de n−1 (PCM 64 + GSM 13); perdas não consecutivas; generaliza a n−2.
- Interleaving: unidades de 5 ms misturadas; sem redundância, mais latência.

---

### AA3, SIP Q1: objetivos do SIP

**Enunciado.** "Diga quais os objetivos a que o protocolo SIP pretende dar resposta?"

**Resposta.**

O SIP (Session Initiation Protocol, RFC 3261) é "um protocolo de controlo (sinalização) da camada de aplicação para criar, modificar e terminar sessões com um ou mais participantes", como chamadas telefónicas pela Internet, distribuição multimédia e conferências multimédia. Nasce da necessidade de criar e gerir sessões dentro das aplicações e de lidar com o comportamento heterogéneo dos utilizadores (mobilidade, vários dispositivos, vários nomes e identificadores). A visão de longo prazo é que todas as chamadas de voz e vídeo passem pela Internet, que as pessoas sejam identificadas por nomes ou endereços de e-mail e não por números de telefone, e que se consiga chegar a alguém onde quer que esteja e qualquer que seja o dispositivo IP que use.

Responde a cinco objetivos (funcionalidades):

1. **Localização do utilizador**: descobrir o endereço IP atual de quem se quer contactar, mapeando um identificador mnemónico (URI SIP, como sip:bob@domain.com, parecido com um e-mail) para o IP do dispositivo em uso. O utilizador muda de IP (DHCP, mobilidade) e tem vários dispositivos (PC, telemóvel, tablet). Daí o registo (REGISTER) e os servidores SIP.
2. **Disponibilidade do utilizador**: saber se a pessoa chamada quer e pode comunicar (aceita, está ocupada, recusa, reencaminha para voicemail).
3. **Capacidades do utilizador**: determinar os media e os parâmetros a usar (tipos de media, codecs, portas), negociados com o SDP no corpo das mensagens. Por exemplo, uma resposta 606 Not Acceptable leva a um novo INVITE com outro codec.
4. **Estabelecimento da sessão**: fixar os parâmetros da sessão nos dois lados, em chamadas ponto-a-ponto e multiparte (fazer tocar, atender: INVITE, 180 Ringing, 200 OK, ACK).
5. **Gestão da sessão**: alterar uma sessão em curso (acrescentar streams de media, mudar de codec, convidar outros participantes, transferir ou colocar em espera) e terminá-la (BYE).

Características que ajudam: textual e baseado no modelo pedido/resposta do HTTP (reutiliza cabeçalhos e códigos de estado); usa os conceitos de pesquisa recursiva e iterativa do DNS; fornece primitivas de serviço, não serviços completos; é um componente independente que se combina com outros protocolos do IETF (RTP para os media, SDP, RTSP); corre sobre TCP, UDP, DCCP, SCTP, etc.; usa a porta 5060.

**Pontos-chave.**

- Criar, modificar e terminar sessões multimédia (sinalização; os media vão por RTP).
- Cinco funções: localização, disponibilidade, capacidades (SDP), estabelecimento, gestão.
- URI tipo e-mail; mobilidade e vários dispositivos; parecido com o HTTP; DNS recursivo e iterativo; primitivas; porta 5060.

---

### AA3, SIP Q2: entidades do SIP

**Enunciado.** "Identifique e descreva as principais entidades que sustentam a operação do protocolo SIP."

**Resposta.**

Os slides dizem que o SIP tem quatro tipos de entidades lógicas (user agent, redirect server, proxy server e registrar), apoiadas por um location service. Em termos de papéis: um cliente envia pedidos e recebe respostas (os UAC e os proxies são clientes); um servidor recebe pedidos e devolve respostas (proxies, UAS, redirect servers e registrars).

| Entidade | Descrição |
| --- | --- |
| **User Agent (UA)** | Existe em cada terminal SIP (softphone, telefone IP). Tem duas partes: o **UAC** (user agent client), que emite pedidos (por exemplo INVITE), e o **UAS** (user agent server), que recebe os pedidos e responde (180 Ringing, 200 OK) |
| **Proxy Server** | É servidor e cliente ao mesmo tempo: recebe pedidos e faz pedidos em nome de outros clientes. Encaminha (route) os pedidos até ao destino e aplica políticas às chamadas (por exemplo, se o utilizador pode ligar). Funciona como as pesquisas **recursivas** do DNS: o pedido continua através dele |
| **Redirect Server** | Não encaminha o pedido. Responde ao cliente com um conjunto alternativo de URIs a contactar (resposta 3xx), e é o cliente que tenta de novo. Funciona como as pesquisas **iterativas** do DNS |
| **Registrar** | Servidor que aceita pedidos REGISTER: quando um UA arranca, regista o seu URI SIP e o IP atual (com prazo de validade, Expires). O registrar coloca essa informação no location service do domínio (endereço SIP, IP associado do dispositivo, estado) |
| **Location Service** | Base de dados com os mapeamentos endereço SIP → endereço IP, usada pelos proxies e pelos redirect servers para saber onde o destinatário pode estar. A decisão pode depender da hora do dia, do estado do utilizador (ocupado → voicemail), etc. |

Normalmente o proxy, o registrar e o location service de um domínio estão na mesma máquina, mas são funções lógicas diferentes.

**Pontos-chave.**

- UA = UAC (pede) + UAS (responde), em cada terminal.
- Proxy: cliente e servidor, encaminha e aplica políticas; recursivo.
- Redirect: devolve 3xx com URIs alternativos; iterativo.
- Registrar: aceita REGISTER e preenche o location service.
- Location service: base de dados SIP → IP, usada pelo proxy e pelo redirect.

---

### AA3, SIP Q3: estabelecimento de uma sessão (mesmo domínio e domínios diferentes)

**Enunciado.** "Ilustre através de um exemplo, o estabelecimento de uma sessão entre dois utilizadores SIP localizados: (i) no mesmo domínio SIP; e (ii) em domínios SIP diferentes."

**Resposta.**

*(i) Mesmo domínio: alice@domain.com chama bob@domain.com.*

```
 Alice (UA)        Proxy/Registrar domain.com        Bob (UA)
     |                        |      <--- (0) REGISTER ---|
     |                        |      ---- 200 OK -------->|
     |-- (1) INVITE bob ----->|                           |
     |<-- 100 Trying ---------|-- (2) INVITE ------------>|
     |                        |<-- (3) 180 Ringing -------|
     |<-- 180 Ringing --------|                           |
     |                        |<-- (4) 200 OK (SDP Bob) --|
     |<-- 200 OK -------------|                           |
     |-- (5) ACK ------------------------------------------>|
     |<=========== (6) media RTP/UDP direto ==============>|
     |-- (7) BYE ------------------------------------------>|
     |<-- 200 OK ------------------------------------------|
```

0. Quando Bob liga o cliente SIP, o UA envia REGISTER sip:domain.com ao registrar do domínio (From/To sip:bob@domain.com, Expires 3600). O registrar guarda no location service que bob@domain.com está no IP atual de Bob e responde 200 OK.
1. Alice quer ligar a Bob mas só sabe o URI. O UAC da Alice envia INVITE sip:bob@domain.com ao proxy do domínio. No corpo vai o SDP com o IP dela, a porta onde quer receber o áudio (por exemplo 38060) e o codec preferido (por exemplo PCM µ-law, payload type 0). O cabeçalho Via indica que usa UDP, e a porta SIP é a 5060.
2. O proxy responde 100 Trying, consulta o location service, obtém o IP de Bob e reencaminha o INVITE para o UA de Bob.
3. O telefone de Bob toca: o UAS responde 180 Ringing, que segue pelo proxy até à Alice.
4. Bob atende: 200 OK com o SDP dele (IP, porta, por exemplo 48753, codec aceite, por exemplo GSM). Se Bob não tiver o codec da Alice, responde 606 Not Acceptable com a lista dos seus codecs, e a Alice envia um novo INVITE.
5. A Alice confirma com ACK (pode ir direto, porque já conhece o IP de Bob).
6. A sessão está estabelecida: o áudio segue diretamente entre os dois por RTP/UDP, sem passar pelo proxy, com o RTCP na porta seguinte.
7. Para terminar, qualquer um envia BYE e o outro responde 200 OK.

*(ii) Domínios diferentes: exemplo dos slides, jim@umass.edu chama keith@poly.edu.*

```
 Jim (UA)   Proxy umass.edu    Registrar poly.edu   Registrar eurecom.fr   Keith (UA)
    |-(1)INVITE->|                    |                     |                  |
    |            |--(2) INVITE ------>|                     |                  |
    |            |<-(3) 3xx (keith@eurecom.fr)              |                  |
    |            |--(4) INVITE ---------------------------->|                  |
    |            |                    |                     |--(5) INVITE ---->|
    |            |                    |                     |<-(6) 180/200 ----|
    |            |<-(7) 180/200 ----------------------------|                  |
    |<-(8)200 OK-|                    |                     |                  |
    |--------------------------- ACK --------------------------------------->|
    |<======================== (9) media RTP direto ========================>|
```

1. Jim (IP 128.119.40.186) envia INVITE keith@poly.edu ao proxy SIP do seu domínio, a UMass.
2. O proxy da UMass descobre, por DNS, o servidor SIP do domínio poly.edu e reencaminha-lhe o INVITE.
3. O servidor da Poly responde com um redirecionamento (3xx): Keith não está lá e deve tentar-se keith@eurecom.fr.
4. O proxy da UMass reencaminha o INVITE ao registrar/servidor SIP da Eurecom.
5. O servidor da Eurecom conhece, pelo location service, o IP atual de Keith (por exemplo 197.87.54.21) e reencaminha o INVITE para o cliente SIP de Keith.
6. a 8. As respostas (180 Ringing, 200 OK com o SDP de Keith) voltam pelo mesmo caminho de servidores até Jim, que confirma com ACK.
9. Os media (RTP) fluem diretamente entre os dois clientes.

Neste exemplo aparecem os dois papéis: o servidor da Poly comporta-se como **redirect** (iterativo: devolve um contacto e é o proxy da UMass que volta a tentar), e o proxy da UMass e o servidor da Eurecom comportam-se como **proxies** (recursivos: encaminham o pedido). Na forma mais comum entre domínios (o "trapézio SIP"), o proxy de origem encontra por DNS o proxy do domínio de destino, e este consulta o seu location service e entrega o INVITE ao destinatário.

**Pontos-chave.**

- Mesmo domínio: REGISTER prévio → INVITE (SDP) ao proxy → location service → INVITE a Bob → 180 → 200 OK (SDP) → ACK → RTP direto → BYE / 200 OK.
- Domínios diferentes: proxy de origem → DNS → servidor do outro domínio → (3xx redirect, se o utilizador mudou) → servidor certo → UA → respostas pelo caminho inverso → ACK → RTP direto.
- Sinalização pelos servidores, media diretos; 606 Not Acceptable para negociar o codec.

---

### AA4, RTP/RTCP Q1a: propósito e articulação numa sessão

**Enunciado.** "Na conceção de diversos serviços em rede, os protocolos Real-Time Protocol (RTP) e Real-Time Control Protocol (RTCP) têm um papel importante. a. Diga qual o propósito destes protocolos e a forma como estão articulados numa mesma sessão."

**Resposta.**

*Propósito do RTP.* O TCP não serve para dados em tempo real: é ponto-a-ponto, não tem noção de temporização e as retransmissões introduzem atrasos arbitrários. O UDP não fornece informação de tempo nem de ordem. O RTP (RFC 3550) suporta o transporte fim-a-fim de dados com características de tempo real (áudio e vídeo interativos ou em streaming), em unicast ou multicast. Define uma estrutura de pacote comum para estes dados, com:

- **tipo de payload** (7 bits): a codificação usada (0 = PCM µ-law 64 kbps, 3 = GSM 13 kbps, 7 = LPC 2,4 kbps, 26 = Motion JPEG, 31 = H.261, 33 = MPEG-2). Se o emissor mudar de codec a meio, indica-o neste campo;
- **número de sequência** (16 bits): +1 por pacote; permite detetar perdas e repor a ordem;
- **timestamp** (32 bits): o instante de amostragem do primeiro octeto do pacote (no áudio a 8 kHz, +160 por chunk de 20 ms); permite reconstruir a temporização e calcular o jitter;
- **SSRC** (32 bits): identifica a fonte do stream, independentemente do endereço de rede. Com mixers, as fontes originais passam a CSRC.

O cabeçalho fixo tem 12 bytes. O RTP corre normalmente sobre UDP (também DCCP), nos sistemas finais: os routers não o veem. Dá interoperabilidade: duas aplicações de telefonia IP que usem RTP podem trabalhar juntas.

*Propósito do RTCP.* Funciona em conjunto com o RTP. Cada participante de uma sessão RTP envia periodicamente pacotes de controlo RTCP a todos os outros, com relatórios de emissor e/ou de recetor: estatísticas úteis à aplicação (número de pacotes enviados, perdidos, jitter entre chegadas), sincronização entre media e identificação dos participantes. O feedback permite controlar o desempenho: o emissor pode modificar a transmissão (por exemplo baixar a taxa se houver muitas perdas). O overhead é mínimo (por exemplo um pacote RTCP a cada 5 s).

*Articulação numa sessão.*

- Uma **sessão RTP** = **canal de dados (RTP) + canal de controlo (RTCP)**.
- O endereço da sessão é um endereço de rede (unicast ou multicast, normalmente um endereço de classe D) + um par de portas. Todos os pacotes RTP e RTCP da sessão usam esse endereço e distinguem-se pela porta: o **RTCP usa a porta do RTP + 1**.
- Com vários media (áudio e vídeo), cada um vai numa sessão separada ou misturados numa só, conforme os codecs (o MPEG mistura áudio e vídeo).
- Para escalar, o RTCP limita-se a **5 % da largura de banda da sessão**: 25 % desse valor para os emissores e 75 % repartidos pelos recetores. Cada participante reduz o seu RTCP à medida que o número de participantes cresce (com R recetores, 75/R cada). Exemplo: vídeo a 2 Mbps → RTCP até 100 kbps → emissor 25 kbps, cada recetor 75/R kbps.

**Pontos-chave.**

- RTP: transporte fim-a-fim de dados em tempo real; PT, seq, timestamp, SSRC; 12 bytes; sobre UDP; só nos sistemas finais.
- RTCP: controlo periódico de todos para todos; estatísticas, feedback, sincronização, identificação.
- Sessão = RTP + RTCP; mesmo endereço; porta RTCP = RTP + 1.
- 5 % da sessão; 25 % emissor, 75 % recetores (75/R).

---

### AA4, RTP/RTCP Q1b: porque se chama "tempo real"?

**Enunciado.** "b. Se o protocolo RTP não garante a entrega de dados em tempo-real, porque razão é designado de 'tempo-real'?"

**Resposta.**

É verdade que o RTP não garante a entrega a tempo: não faz reserva de recursos, não dá garantias de QoS, não garante a entrega dos pacotes nem impede a entrega fora de ordem. Os routers não distinguem o RTP de outro tráfego UDP best-effort (podem aplicar serviços diferenciados, mas nada garante que os pacotes cheguem a tempo).

Chama-se "tempo real" porque fornece às aplicações a informação de que precisam para lidar com dados de tempo real nos extremos:

- o **timestamp** representa a noção de tempo real associada aos media (o instante de amostragem, em unidades de amostragem). Permite ao recetor reproduzir cada pacote no instante certo, reconstruindo a temporização original apesar do jitter (é a base do playout fixo e adaptativo), calcular o jitter e sincronizar streams diferentes (com o RTCP). Se um frame ocupa vários pacotes, todos têm o mesmo timestamp;
- o **número de sequência** permite detetar perdas e reordenar;
- o **tipo de payload** e o **SSRC** identificam o conteúdo e a fonte, permitindo descodificar e misturar corretamente.

Ou seja, o RTP "permite a reconstrução da temporização, a deteção de perdas e a identificação do conteúdo" [SIP-RTP slides]. O "tempo real" refere-se ao tipo de dados que transporta e aos mecanismos de temporização que oferece, não a uma garantia de entrega. As garantias, se existirem, vêm da rede (QoS) ou da aplicação (buffers, FEC).

**Pontos-chave.**

- Não garante: sem reserva, sem QoS, sem entrega garantida; os routers só veem UDP.
- Chama-se tempo real porque transporta media de tempo real e dá os meios para os tratar.
- Timestamp = instante de amostragem → temporização, jitter, sincronização; seq → perdas e ordem; PT e SSRC → conteúdo e fonte.

---

### AA4, RTP/RTCP Q1c: tipos de reports do RTCP

**Enunciado.** "c. Descreva resumidamente que tipo de reports o RTCP contempla e a sua finalidade."

**Resposta.**

| Report | Quem envia e conteúdo | Finalidade |
| --- | --- | --- |
| **Sender Report (SR)** | Os emissores ativos. SSRC do stream RTP, hora atual (wall-clock/NTP) e timestamp RTP correspondente, nº total de pacotes enviados, nº total de octetos enviados | O recetor estima o débito médio e o tamanho médio dos pacotes; distingue interrupções da receção (pausa do emissor vs problema de rede); a associação timestamp RTP ↔ wall-clock permite **sincronizar** streams diferentes (lip-sync entre áudio e vídeo), porque os timestamps RTP de cada stream estão ligados a relógios de amostragem diferentes |
| **Receiver Report (RR)** | Os recetores, um bloco por cada fonte recebida. Fração de pacotes perdidos desde o último report, total de pacotes perdidos desde o início, maior nº de sequência recebido, jitter médio entre chegadas (média móvel) | Dá ao emissor (e aos outros participantes) a qualidade da receção, para adaptar a transmissão (baixar a taxa ou mudar de codec se houver perdas), diagnosticar problemas (locais ou da rede) e, com o jitter, ter uma ideia do buffer de playout do recetor |
| **Source Description (SDES)** | Todos. E-mail, nome do utilizador (CNAME), SSRC do stream RTP associado | Mapeia o SSRC para o utilizador ou host e identifica e acompanha os participantes |
| (também) **BYE** e **APP** | BYE: um participante sai da sessão; APP: funções específicas da aplicação | Gestão da sessão e extensões |

Para o RTCP não se tornar um problema de escala (o tráfego agregado cresce linearmente com o número de recetores R), limita-se a 5 % da largura de banda da sessão (75 % para os recetores, 25 % para o emissor). Cada participante calcula o seu período de envio dividindo o tamanho médio dos pacotes RTCP pela taxa que lhe cabe.

**Pontos-chave.**

- SR: hora + timestamp RTP + pacotes e octetos enviados → débito, distinguir pausa vs rede, sincronizar áudio e vídeo.
- RR: fração perdida, total perdido, maior seq, jitter → feedback para adaptar o emissor.
- SDES: CNAME, nome, e-mail ↔ SSRC → identificar os participantes.
- BYE e APP; limite de 5 % (75/25).

---

### AA4, SCTP/QUIC Q1a: motivação

**Enunciado.** "1. Apesar do TCP ser dos protocolos de transporte mais usado na Internet, apresenta características que podem ser um inconveniente para certas aplicações. a. Explique a motivação subjacente ao aparecimento de protocolos como o SCTP e o QUIC."

**Resposta.** É a pergunta **T2** acima (motivações do SCTP e do QUIC): escreve essa resposta completa.

---

### AA4, SCTP/QUIC Q1b: características do SCTP e aplicações

**Enunciado.** "b. Descreva as características do protocolo SCTP, salientando as funcionalidades oferecidas ao nível aplicacional. Dê exemplos de aplicações ou serviços que podem beneficiar do seu uso."

**Resposta.**

O SCTP (Stream Control Transmission Protocol, RFC 4960, 2007) é um protocolo de transporte que corre diretamente sobre IP, ao lado do TCP e do UDP. Como o TCP, oferece transferência **fiável, full-duplex, unicast e orientada à ligação** (chamada **associação**), com retransmissões e controlo de fluxo e de congestão do mesmo tipo. Ao contrário do TCP e do UDP, oferece novas opções de entrega, particularmente úteis para a sinalização telefónica e para aplicações multimédia. Um pacote SCTP tem um cabeçalho comum (portas, verification tag, checksum CRC32) seguido de vários **chunks** (de dados ou de controlo: DATA, INIT, SACK, HEARTBEAT…).

Funcionalidades para a aplicação:

| Funcionalidade | Como funciona | O que dá à aplicação |
| --- | --- | --- |
| **Orientação à mensagem (framing)** | Cada mensagem da aplicação vai num ou mais chunks DATA, e o recetor entrega-a inteira. As fronteiras preservam-se | A aplicação lê mensagens completas, sem ter de marcar registos nem usar push |
| **Multistreaming** | Uma associação tem até ~64k streams, cada um com a sua ordem. Uma perda só atrasa as mensagens do seu stream | Elimina o head-of-line blocking entre fluxos independentes: os objetos de uma página web, o áudio, o vídeo e o texto de uma sessão multimédia, as várias chamadas de uma ligação de sinalização |
| **Entrega ordenada ou não ordenada** | Fiabilidade e ordem são separadas: cada mensagem pode ser marcada como não ordenada e é entregue mal chega | Mensagens independentes não esperam por outras; fiabilidade sem sequenciação |
| **Multihoming** | Cada endpoint pode ter vários IPs (com uma só porta). Escolhe-se um destino primário, e os dados novos vão só para ele; os outros caminhos são monitorizados com HEARTBEAT/HEARTBEAT-ACK e, se o primário falhar, o tráfego passa para um alternativo. Serve para **redundância, não para balanceamento de carga** | Alta disponibilidade: a associação sobrevive à falha de uma interface, de um caminho ou de um ISP, sem esperar pela reconvergência do encaminhamento |
| **4-way handshake com cookie** | INIT → INIT-ACK (com cookie assinado com o estado) → COOKIE-ECHO (pode já levar dados) → COOKIE-ACK. O servidor não guarda estado até receber o cookie válido | Proteção contra SYN flooding (sem associações semiabertas) e possibilidade de enviar dados no 3.º passo |
| **ACKs seletivos (SACK) obrigatórios** | O recetor indica exatamente que blocos recebeu | Recuperação de perdas mais eficiente |
| **Fecho** | Encerramento sem half-close (SHUTDOWN em 3 passos) | Mais simples; o TCP permite half-closed, o SCTP não |
| **Outros** (tabela do slide) | Fiabilidade parcial opcional, ECN, Path MTU discovery, fragmentação dos dados | |

*Aplicações e serviços que beneficiam:*

- **Sinalização telefónica sobre IP** (SIGTRAN: transporte de mensagens SS7 entre centrais e gateways), a razão de ter nascido: muitas transações independentes, que precisam de fiabilidade sem HOL blocking e de alta disponibilidade (multihoming).
- **Sinalização de redes móveis e de operadores** (por exemplo Diameter, interfaces entre nós de 4G e 5G).
- **SIP sobre SCTP** e outras sinalizações de sessão.
- **Aplicações multimédia** com vários fluxos (áudio, vídeo, texto, controlo) na mesma associação, sem que uma perda num bloqueie os outros. Os data channels do WebRTC usam SCTP (sobre DTLS e UDP).
- **Transferência de vários objetos ou ficheiros** (uma página web com muitos objetos, um mget de vários ficheiros): um stream por objeto.
- **Sistemas de alta disponibilidade** com hosts de várias interfaces (cabo e wireless, dois ISPs): servidores críticos, clusters.

**Pontos-chave.**

- Como o TCP: fiável, full-duplex, orientado à ligação (associação), controlo de congestão; diretamente sobre IP; chunks; CRC32.
- Novidades: mensagens; multistreaming (64k, sem HOL); ordenado ou não ordenado; multihoming (primário + heartbeats; redundância, não balanceamento; uma porta); 4-way handshake com cookie (anti-SYN flood); SACK; sem half-close.
- Aplicações: SIGTRAN/SS7, Diameter, SIP, multimédia multi-fluxo, WebRTC data channels, vários objetos ou ficheiros, alta disponibilidade.

---

### AA4 Q2 (só 25/26): SCTP vs TCP vs UDP

**Enunciado.** "Faça uma Avaliação comparativa dos protocolos SCTP, TCP e UDP em relação aos seus serviços levando em conta: 'Reliable data transfer'; 'Unordered data delivery', 'Selective acks', 'Multistreaming' e 'Multihoming'. Explique o funcionamento de cada serviço e para cada um dê exemplos de aplicações que baseadas em cada um deles."

**Resposta.**

Tabela do slide [SIP-QUIC 66]; os cinco serviços pedidos estão a negrito:

| Serviço | SCTP | TCP | UDP |
| --- | --- | --- | --- |
| Full-duplex | sim | sim | sim |
| Orientado à ligação | sim | sim | não |
| **Reliable data transfer** | sim | sim | não |
| Fiabilidade parcial | opcional | sim (como está no slide) | não |
| Entrega ordenada | sim | sim | não |
| **Unordered data delivery** | sim | não | sim |
| Controlo de fluxo e de congestão | sim | sim | não |
| ECN | sim | sim | não |
| **Selective acks** | sim | opcional | não |
| Preserva fronteiras das mensagens | sim | não | sim |
| Path MTU discovery | sim | sim | não |
| Fragmentação dos dados da aplicação | sim | sim | não |
| **Multistreaming** | sim | não | não |
| **Multihoming** | sim | não | não |
| Proteção contra SYN flooding | sim | não | n/a |
| Half-closed connections | não | sim | n/a |

*Funcionamento de cada serviço e exemplos:*

1. **Reliable data transfer** (transferência fiável): o emissor numera os dados (números de sequência no TCP; TSN por chunk no SCTP), o recetor confirma com ACKs, e o que não é confirmado dentro do timeout (ou com ACKs duplicados ou gaps) é retransmitido. O checksum deteta corrupção. Resultado: tudo chega, sem erros e sem duplicados.
   - TCP e SCTP oferecem-no; o UDP não (só tem checksum: o que se perde, perdeu-se).
   - Exemplos: TCP → web (HTTP/1.1, HTTP/2), e-mail (SMTP, IMAP), transferência de ficheiros (FTP, SFTP), SSH. SCTP → sinalização telefónica (SIGTRAN), Diameter. UDP (onde a fiabilidade não compensa o atraso) → VoIP/RTP, jogos, DNS (a aplicação repete o pedido).
2. **Unordered data delivery** (entrega não ordenada): o recetor entrega cada mensagem à aplicação mal chega, sem esperar pelas anteriores.
   - No SCTP é opcional por mensagem (flag U do chunk DATA): fiável mas não ordenada, o que evita o HOL blocking.
   - No UDP é a única opção (não há ordem nenhuma).
   - O TCP entrega sempre em ordem estrita.
   - Exemplos: SCTP → mensagens de sinalização independentes (transações de chamadas diferentes), notificações e eventos. UDP → DNS, VoIP e streaming ao vivo (a aplicação reordena pelo número de sequência RTP ou descarta), jogos (só interessa o estado mais recente).
3. **Selective acks** (SACK): em vez de confirmar só o último byte recebido em ordem (ACK cumulativo), o recetor indica também os blocos recebidos depois de um buraco. O emissor retransmite só o que falta, em vez de tudo desde a perda (go-back-N), o que é muito melhor com várias perdas por janela.
   - No SCTP é obrigatório (chunk SACK com gap blocks); no TCP é uma opção negociada no handshake (SACK option); o UDP não tem ACKs.
   - Exemplos: transferências grandes em redes com perdas ou com produto largura de banda × atraso alto (wireless, satélite, downloads de ficheiros grandes, backups) em TCP com SACK; toda a transferência SCTP.
4. **Multistreaming**: uma associação SCTP tem vários streams lógicos (até ~64k), cada um com a sua sequência (stream ID + stream sequence number). A perda de um chunk só bloqueia o seu stream; os outros continuam a ser entregues.
   - Só o SCTP. No TCP seria preciso abrir várias ligações (como os browsers com HTTP/1.1) ou multiplexar na aplicação (HTTP/2, que continua a sofrer HOL no TCP). O UDP não tem o conceito.
   - Exemplos: uma página web com muitos objetos (um stream por objeto); uma sessão multimédia com áudio, vídeo e texto; sinalização com muitas chamadas em paralelo (um stream por chamada); um mget de vários ficheiros; WebRTC data channels. (O QUIC trouxe a mesma ideia para a web: streams independentes no HTTP/3.)
5. **Multihoming**: cada endpoint SCTP anuncia na associação um conjunto de endereços IP (com uma só porta). Um caminho é o primário, e os dados novos vão só por ele; os restantes são monitorizados com heartbeats e, se o primário falhar, as retransmissões e o tráfego passam para um alternativo, sem cortar a associação. Serve para redundância, não para balanceamento.
   - TCP e UDP ligam um único IP a um único IP: se a interface ou o caminho falhar, a ligação cai.
   - Exemplos: servidores de sinalização de operadores com duas redes ou dois ISPs (redundância de telecomunicações); hosts com cabo e wireless, ou Wi-Fi e 4G; clusters e servidores de alta disponibilidade.

Conclusão:

- O **UDP** é o serviço mínimo (rápido, sem garantias, preserva mensagens), para aplicações que preferem pontualidade a fiabilidade.
- O **TCP** é fiável e ordenado, mas é um byte stream único, sem multihoming e vulnerável a SYN flood.
- O **SCTP** junta o melhor dos dois (fiabilidade do TCP, mensagens e entrega não ordenada como o UDP) e acrescenta multistreaming, multihoming e proteção contra SYN flood.

**Pontos-chave.**

- Fiável: SCTP sim, TCP sim, UDP não (web, e-mail, FTP; SIGTRAN; vs VoIP, DNS, jogos).
- Não ordenado: SCTP sim (opcional), TCP não, UDP sim (sinalização independente; DNS, VoIP).
- SACK: SCTP sim, TCP opcional, UDP não (retransmite só o que falta; redes com perdas).
- Multistreaming: só SCTP (sem HOL; páginas web, multimédia, chamadas paralelas).
- Multihoming: só SCTP (redundância com primário + heartbeats; operadores, alta disponibilidade).

---

### AA4 Q3 (só 25/26): tempos de estabelecimento de ligação TCP, TCP+TLS e QUIC

**Enunciado.** "Faça uma análise comparativa entre os tempos para estabelecimento de conexão entre os protocolos TCP, TCP+TLS e QUIC. Em cada situação descreva como é o processo de estabelecimento de conexão levando em conta o cenário de uma nova conexão."

**Resposta.**

Os slides [SIP-QUIC 70 e 76] comparam o número de RTTs até a aplicação poder enviar dados.

| Pilha | Ligação nova | Ligação retomada | Exemplo do slide Google (RTT = 100 ms) |
| --- | --- | --- | --- |
| TCP (sem segurança) | 1 RTT | 1 RTT | 100 ms |
| TCP + TLS 1.2 | **3 RTT** | 2 RTT | 300 ms (novo), 200 ms (repetido) |
| TCP + TLS 1.3 | **2 RTT** | 1 RTT | |
| QUIC (com TLS 1.3 integrado) | **1 RTT** | **0 RTT** | 100 ms (novo), 0 ms (repetido) |

*Processo numa ligação nova:*

1. **TCP**: 3-way handshake. O cliente envia SYN (com o seu número de sequência inicial), o servidor responde SYN-ACK e o cliente envia ACK. Os dados da aplicação podem ir logo a seguir (ou com o ACK): **1 RTT** antes do primeiro pedido. Não há cifra: os dados vão em claro.
2. **TCP + TLS 1.2**: primeiro o handshake TCP (1 RTT). Depois o handshake TLS 1.2, que precisa de 2 RTT:
   - (i) ClientHello (versões e cifras suportadas, número aleatório) → ServerHello + Certificate + ServerHelloDone;
   - (ii) ClientKeyExchange + ChangeCipherSpec + Finished → ChangeCipherSpec + Finished.

   Só então se podem enviar dados cifrados: **3 RTT** no total. Numa retoma (session ID ou ticket) o TLS abrevia para 1 RTT: 2 RTT no total.
3. **TCP + TLS 1.3**: o TLS 1.3 reduziu o seu handshake para 1 RTT. O cliente envia logo no ClientHello a sua parte da troca de chaves (key share), e o servidor responde ServerHello + key share + certificado + Finished, já cifrados. Total: 1 (TCP) + 1 (TLS) = **2 RTT**. Na retoma, o slide indica 1 RTT (só o handshake TCP, com os dados enviados com as chaves da sessão anterior).
4. **QUIC**: corre sobre UDP, por isso não há handshake de transporte separado. O handshake QUIC **combina a negociação dos parâmetros de transporte e a criptográfica** (TLS 1.3) na mesma troca. Numa ligação nova:
   - o cliente envia um pacote Initial com o ClientHello do TLS 1.3, a sua key share e os parâmetros de transporte (com um Connection ID);
   - o servidor responde com o ServerHello, o certificado, os seus parâmetros e o Finished;
   - ao fim de **1 RTT** o cliente já tem chaves e envia os dados da aplicação (com o seu Finished).

   Numa ligação a um servidor já contactado, o cliente reutiliza a chave da sessão anterior e envia os dados **logo no primeiro pacote (0-RTT)**.

*Comparação.* Para um RTT de 100 ms, abrir uma ligação segura nova custa 300 ms com TCP+TLS 1.2, 200 ms com TCP+TLS 1.3 e 100 ms com QUIC; numa repetição, 200 ms, 100 ms e 0 ms. A vantagem do QUIC vem de juntar o transporte e a criptografia num só handshake e de não depender do handshake do TCP. Como uma página web abre muitas ligações curtas, isto reduz muito o tempo de carregamento, sobretudo em redes com RTT alto (móveis). Nota (não está nos slides): os dados 0-RTT do QUIC e do TLS 1.3 podem ser repetidos por um atacante (replay), por isso só se usam em pedidos idempotentes.

**Pontos-chave.**

- Nova: TCP 1 RTT; TCP+TLS 1.2 3 RTT; TCP+TLS 1.3 2 RTT; QUIC 1 RTT.
- Retoma: TLS 1.2 2 RTT; TLS 1.3 1 RTT; QUIC 0 RTT.
- TCP: SYN, SYN-ACK, ACK. TLS 1.2: 2 RTT extra (Hello, KeyExchange/Finished). TLS 1.3: 1 RTT extra (key share no ClientHello). QUIC: transporte + TLS 1.3 numa só troca, sobre UDP.
- Google com RTT = 100 ms: 100 / 300 (200) / 100 (0) ms.

---

### AA4 Q4 (só 25/26): HTTP/1.1 vs HTTP/2 vs HTTP/3

**Enunciado.** "No HTTP/3 não utiliza TCP na camada de transporte. Faça uma avaliação comparativa entre HTTP/1.1, HTTP/2 e HTTP/3 levando em conta as diferenças relacionadas à camada de transporte e ainda relacionadas aos aspetos de segurança. Comente as vantagens e desvantagens associadas."

**Resposta.**

As três versões partilham a mesma semântica HTTP (métodos, cabeçalhos, códigos de estado). A pilha muda por baixo [SIP-QUIC 72]:

```
HTTP/1.1            HTTP/2            HTTP/3
TLS/SSL (opcional)  TLS 1.2+          QUIC (com TLS 1.3 integrado)
TCP                 TCP               UDP
IPv4/IPv6           IPv4/IPv6         IPv4/IPv6
```

*Camada de transporte.*

- **HTTP/1.1 (TCP)**:
  - ligações persistentes, mas cada ligação TCP só transporta um pedido/resposta de cada vez (o pipelining existe, mas quase não se usa, porque as respostas têm de vir por ordem: HOL blocking ao nível do HTTP);
  - para paralelizar, os browsers abrem várias ligações TCP por servidor (tipicamente até 6), cada uma com o seu handshake, o seu slow start e o seu controlo de congestão; isto custa RTTs, memória e justiça na rede;
  - cabeçalhos em texto, repetidos em cada pedido.
- **HTTP/2 (TCP)**:
  - uma única ligação TCP por servidor, com framing binário e **multiplexagem** de vários streams (pedidos e respostas intercalados em frames);
  - prioridades e compressão de cabeçalhos (HPACK);
  - resolve o HOL do HTTP, mas **o HOL do TCP continua**: como tudo vai no mesmo byte stream ordenado, a perda de um único segmento TCP bloqueia todos os streams até à retransmissão. Com perdas, pode ser pior que várias ligações HTTP/1.1;
  - continua a pagar o handshake TCP + TLS (2–3 RTT).
- **HTTP/3 (QUIC sobre UDP)**:
  - os streams são do próprio QUIC e são independentes: uma perda só atrasa o stream afetado, o que **elimina o HOL blocking** de transporte;
  - estabelecimento em 1 RTT (0 RTT na retoma);
  - **migração de ligação**: a ligação é identificada por um Connection ID e sobrevive à mudança de IP ou de rede (Wi-Fi ↔ 4G);
  - controlo de congestão e recuperação de perdas melhorados e implementados em espaço de utilizador (evoluem sem mudar o kernel);
  - compressão de cabeçalhos QPACK (adaptada a streams sem ordem entre si).

*Segurança.*

- **HTTP/1.1**: TLS opcional (o slide diz "TLS/SSL (optional)"). Pode correr em claro (http://), sujeito a escuta e modificação. Com HTTPS, o TLS é uma camada separada sobre o TCP, e os cabeçalhos TCP vão sempre em claro.
- **HTTP/2**: assenta em TLS 1.2 ou superior (a norma admite HTTP/2 sem TLS, mas os browsers só o usam com TLS). Exige cifras fortes. Os cabeçalhos TCP continuam em claro e vulneráveis a manipulação por middleboxes (por exemplo RST injetados).
- **HTTP/3**: o TLS 1.3 é **obrigatório e integrado** no QUIC: não há QUIC sem cifra. Além dos dados, o QUIC cifra quase todo o cabeçalho de transporte (incluindo os números de pacote) e autentica o resto, o que dá mais privacidade e impede que middleboxes leiam ou alterem o transporte (menos ossificação). Usa só as cifras modernas do TLS 1.3. Riscos próprios: o 0-RTT é vulnerável a replay, e o UDP pode ser usado para amplificação (o QUIC limita o que o servidor envia antes de validar o endereço do cliente).

*Vantagens e desvantagens.*

| | Vantagens | Desvantagens |
| --- | --- | --- |
| HTTP/1.1 | Simples, universal, fácil de depurar (texto); funciona em qualquer rede; TLS opcional serve conteúdo não sensível | Sem multiplexagem; HOL no HTTP; muitas ligações TCP (mais handshakes, mais estado); cabeçalhos repetidos; segurança não garantida |
| HTTP/2 | Uma ligação, multiplexagem, prioridades, HPACK: muito mais eficiente que 1.1; TLS 1.2+ na prática | HOL do TCP: uma perda bloqueia todos os streams; handshake TCP+TLS lento; a ligação cai quando o IP muda |
| HTTP/3 | Sem HOL entre streams; 1 RTT / 0 RTT; migração de ligação; TLS 1.3 obrigatório e cabeçalhos cifrados; evolui em espaço de utilizador; melhor em redes móveis e com perdas | O UDP é bloqueado ou limitado por algumas firewalls e redes empresariais (é preciso fallback para HTTP/2); mais CPU (cifra de todos os pacotes, pilha em espaço de utilizador, menos offload no hardware); ferramentas de diagnóstico e inspeção menos maduras (os cabeçalhos cifrados dificultam o troubleshooting e a segurança corporativa); 0-RTT com risco de replay |

**Pontos-chave.**

- Pilhas: 1.1 = (TLS opcional)/TCP; 2 = TLS 1.2+/TCP; 3 = QUIC (TLS 1.3)/UDP.
- 1.1: várias ligações, HOL no HTTP, texto. 2: multiplexagem numa ligação TCP, HPACK, mas HOL no TCP. 3: streams QUIC independentes, 1/0 RTT, migração, QPACK.
- Segurança: opcional → TLS 1.2+ na prática → TLS 1.3 obrigatório e integrado + cabeçalhos cifrados.
- Contras do 3: UDP bloqueado (fallback), CPU, ferramentas, replay do 0-RTT.

## 6. Cheatsheet: números e regras para decorar

| Tema | O que decorar |
| --- | --- |
| Distribuição C/S | D = max{N·F/us, F/dmin}; não depende de ui; linear em N |
| Distribuição P2P | D = max{F/us, F/dmin, N·F/(us+Σui)}; nunca pior que C/S; empata quando F/dmin domina |
| Unidades da ficha 1 | dados: 1 kbit = 1024 bits; débitos: 1 kbps = 1000 bit/s |
| PCM | amostras/s × log₂(níveis) (telefone 8000 × 8 = 64 kbps; CD 1,411 Mbps; 16 000 × 10 = 160 kbps) |
| Volume | débito × tempo ÷ 8 = bytes |
| Atraso inicial de buffering | bits até ao playout ÷ débito de chegada |
| VoIP | < 150 ms bom, > 300 ms mau; chunk de 20 ms = 160 B a 64 kbps; perdas toleráveis 1–10 %; ~80 kbps com cabeçalhos |
| Playout | fixo: t + q; adaptativo: tᵢ + dᵢ + K·vᵢ, só no início do talk spurt; α ≈ 0,1 |
| FEC simples | n+1 chunks, overhead 1/n, recupera 1 perda em n+1, mais atraso de playout |
| Piggyback | PCM 64 kbps + GSM 13 kbps de n−1; perdas não consecutivas; generaliza a n−2 |
| Interleaving | unidades de 5 ms em pacotes diferentes; sem redundância; mais latência |
| Streaming UDP | taxa constante cega à congestão; playout 1–2 s; RTP/RTCP + RTSP; firewalls |
| DASH | chunks × taxas, manifest, cliente decide quando, que taxa e que servidor |
| BitTorrent | torrent = peers; tracker = servidor; rarest first; top 4 de 10 em 10 s; unchoke otimista de 30 em 30 s |
| CDN | enter deep (Akamai, dentro das redes de acesso) vs bring home (POPs, poucos clusters grandes) |
| RTP | sobre UDP; cabeçalho de 12 B; PT 7 bits, seq 16, timestamp 32 (instante de amostragem), SSRC 32; sem QoS nem garantia de entrega |
| Payload types | 0 PCM µ-law 64 kbps; 3 GSM 13 kbps; 7 LPC 2,4 kbps; 26 Motion JPEG; 31 H.261; 33 MPEG-2 |
| RTCP | porta RTP + 1; 5 % da sessão: 25 % emissor, 75 % recetores (75/R); SR, RR, SDES, BYE, APP |
| SIP | porta 5060; sobre TCP, UDP, DCCP, SCTP; REGISTER, INVITE, ACK, CANCEL, BYE, OPTIONS; 1xx–6xx; 606 Not Acceptable; SDP no corpo; proxy recursivo, redirect iterativo |
| SCTP | RFC 4960; SIGTRAN 1998; 4-way handshake (INIT, INIT-ACK + cookie, COOKIE-ECHO, COOKIE-ACK); 64k streams; CRC32; multihoming para redundância; uma porta por endpoint; sem half-close |
| QUIC | Google 2012, RFC 9000 (2021); sobre UDP; TLS 1.3 integrado; base do HTTP/3 (RFC 9114, 2022); sem HOL entre streams; migração de caminho; controlo de fluxo por créditos |
| Handshakes | nova: TCP 1, TCP+TLS1.2 3, TCP+TLS1.3 2, QUIC 1 RTT; retoma: 2 / 1 / 0 RTT |
| IGMP | host ↔ router da LAN (MLD em IPv6); v1 Query/Report; v2 Leave + querier; v3 filtra fontes (SSM); supressão de reports com timer aleatório |
| PIM-SM | opt-in, partilhada com RP por defeito (+ árvores por fonte), Join (\*,G), dados encapsulados para o RP, soft-state, DR na LAN |
| PIM-DM | opt-out, flood & prune com RPF, só árvores por fonte, Prune (S,G), Graft com Graft-Ack (único ACK do PIM), prune expira, estado em todos |
| Fluxo de desenho em SM | tabela RPF → IGMP Report → Join (\*,G) para o RP, que pára no primeiro router já na árvore → dados fonte ⇢ RP (unicast) → RP → recetores → saída: Leave, Query, Prune |
| Fluxo de desenho em DM | flooding com RPF → Prunes → Graft ao entrar (sobe até ao primeiro router que ainda recebe) + Graft-Ack → Prune ao sair |
| Fluxo de desenho em (S,G) opt-in | Join (S,G) para cada fonte, até à raiz (router da fonte) ou ao primeiro router já na árvore; árvores finais iguais às do DM |

## 7. O que continua incerto (confirmar com o professor ou com colegas)

1. **O formato do teste** vem de um único relato de memória, de um ano não indicado, e o docente atual (slides 26/27) pode ter mudado o formato. Os pesos (V/F, multicast, contas, desenvolvimento) não estão confirmados.
2. **Material permitido** (calculadora, folha de consulta): não aparece em nenhuma fonte.
3. **Convenção de unidades no teste**: a AA1 avisa que 1 kbit = 1024 bits. Se o teste não disser nada, não sei se o professor quer 2³⁰ ou 10⁹. Escreve a convenção que usas e, se tiveres tempo, dá os dois valores. O mesmo para MB (10⁶ ou 2²⁰) na AA3 Q1.
4. **Opt-in sem RP**: se o enunciado do desenho for opt-in e não indicar RP, não sei se o professor espera a árvore partilhada (PIM-SM por defeito) ou árvores por fonte (S,G). O relato fala em "(S,\*) ou (S,X)". Escreve a tua hipótese no início da resposta ("assumo PIM-SM com RP em X" ou "assumo árvores por fonte").
5. **Pormenor esperado no desenho**: não sei se o professor exige as mensagens IGMP (Report, Leave, Query), o Graft-Ack, ou o Register/Register-Stop (este último não está nos slides). Nem se a ligação fonte → router conta como parte da árvore (o slide 17 sugere que não).
6. **Skype "supernós e clientes"**: depende de a frase pretender ser a lista completa (falta o servidor de login).
7. **Piggyback "de grau N"**: o termo não aparece nos slides; a resposta depende da definição usada no enunciado.
8. **"Enter deep é a melhor forma"**: F se for absoluto; a formulação real é desconhecida.
9. **"Com interleaving não existe overhead"**: pelo slide ("no redundancy overhead") é V, mas se o professor contar a latência como overhead é F.
10. **Fiabilidade parcial do TCP**: o slide 66 diz "yes" para o TCP, mas o TCP não tem fiabilidade parcial (na tabela original da literatura é "no"). Se sair em V/F, segue o slide, mas confirma.
11. **TLS 1.3 na retoma**: o slide diz 1 RTT (TCP + dados); o TLS 1.3 também permite 0-RTT early data sobre TCP, mas isso não está nos slides. Segue o slide.
12. **"Um RTT do nó mais próximo"** (V/F do multicast): a ideia do relato é que a árvore não muda; a resposta exata depende da formulação.
13. **Ficha AA3 SIP Q3**: os slides usam jim@umass.edu → keith@poly.edu → keith@eurecom.fr; o resumo de 2022 usa upenn/nyu. O mecanismo é igual; usa o dos slides.

