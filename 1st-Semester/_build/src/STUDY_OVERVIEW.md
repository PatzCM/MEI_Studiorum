# A. Visão geral

!!! obj "Para que serve este documento"
    Num só sítio: as três provas, o que cada disciplina **realmente** cobre, o que abrir primeiro, as **discrepâncias** encontradas entre fontes e o que **não foi possível verificar**.

## A1. Calendário

| Prova | Data e hora | Dossier | Prioridade agora |
|---|---|---|---|
| **ESR**: Engenharia de Serviços em Rede | Segunda **14/12/2026**, 17:00–20:00 | `ESR/ESR_STUDY_GUIDE` | 1.ª até 14/12 |
| **DAA**: Dados e Aprendizagem Automática | Quarta **16/12/2026**, 09:00–12:00 | `DAA/DAA_STUDY_GUIDE` | Em paralelo, e 1.ª a 15/12 |
| **RAS**: Requisitos e Arquiteturas de Software | Sexta **18/12/2026**, 16:00–19:00 (**a confirmar**) | `RAS/RAS_STUDY_GUIDE` | A partir da tarde de 16/12 |

## A2. O que abrir primeiro hoje

1. **ESR** (bloco das 15:00): `ESR/ESR_STUDY_GUIDE.html` → A3 (mapa) → D2 (formato) → B1.4 + E1.1.
2. **DAA** (16:50): `DAA/DAA_STUDY_GUIDE.html` → A1 → E1 (corrigir o código de 2025/26) → C2.
3. **RAS** (19:00): `RAS/RAS_STUDY_GUIDE.html` → A1/A3 → B2, B4 → B11 (Observer).

O plano completo, com tarefas pequenas e verificáveis, está em `study_plan.md` (resumido em C).

## A3. Âmbito real de cada disciplina

| Disciplina | O que as fontes mostram | Formato de prova observado |
|---|---|---|
| **ESR** | 4 blocos: paradigmas (C/S, P2P, CDN, DASH); multimédia (streaming, VoIP); transporte e sinalização (RTP/RTCP, SIP, SCTP, QUIC); multicast (IGMP, PIM-SM/DM) | V/F com desconto; esquema de multicast; contas C/S vs P2P; desenvolvimento. Baseado **num único relato de aluno**; não há prova oficial |
| **DAA** | **Machine Learning**: preparação de dados, regressão, árvores, ensembles, RNA, SVM, clustering, reforço, avaliação | **5 grupos, 20 v** (estável desde 2023): lacunas 4; desenvolvimento 4; V/F justificados 4; **corrigir código sklearn 6**; escolha V/F 2 |
| **RAS** | Requisitos (RF/RNF, ER, escrita, levantamento, UML) e arquitetura (riscos, táticas, padrões, estilos, refatoração) | V/F em grupos de 5 com ±; caso prático (user stories, RNF, **Observer em UML**, arquitetura) |

# B. Discrepâncias e lacunas

## B1. Discrepâncias entre fontes (assinaladas, não resolvidas arbitrariamente)

| # | Disciplina | Discrepância | Onde está tratada |
|---|---|---|---|
| 1 | DAA | A missão fala em "algoritmos e complexidade", mas todos os materiais são de **Machine Learning** | DAA A (início) |
| 2 | RAS | Data do teste: diapositivos "**Dec 16** (to be confirmed)" vs a tua data **18/12** | RAS A1 |
| 3 | DAA | O PL2 chama **Sensitivity** à precision e **Specificity** ao recall, contra as definições padrão | DAA B3.2 |
| 4 | DAA | A Aula 4 põe `max_depth` em pós-poda; a PL5 e a Ficha 5 tratam-no como **pré-poda** | DAA B5 |
| 5 | DAA | Aula 10: fórmula Q com "Alfa" num diapositivo e "Gamma" noutro | DAA B10 |
| 6 | DAA | PL10b: "If rate = 1, nothing is added to current Q-value" está incorreto (com α = 1 há substituição total) | DAA B10 |
| 7 | ESR | A tabela SCTP/TCP/UDP do PDF está **mal extraída** (colunas desalinhadas) | ESR B4.2 |
| 8 | RAS | Os diapositivos classificam o Strategy como **estrutural**; o GoF classifica-o como **comportamental** | RAS B11 |
| 9 | RAS | Os microserviços aparecem nos testes (2024) mas **não** nos diapositivos 26/27 | RAS B12 |
| 10 | ESR | Ficheiros de outra disciplina na pasta ESR (`TP2_Redes_Fixas_figuras_boas.pdf` = RFM/MPLS) | ESR C1; inventário |
| 11 | RAS | Duas cópias quase idênticas do livro JMF (`Manual_JMF.pdf` e `TP2/Springer-…`, 237 p., hashes diferentes) | Inventário |

## B2. O que não foi possível verificar

- **ESR**: não há prova oficial (só um relato de memória). Não há soluções oficiais das fichas AA. Os diapositivos 25–26 de multicast (detalhe do PIM-SM) não têm texto extraível. Não há regras sobre material permitido.
- **DAA**: não há diapositivos da Aula 1 nem da Aula 7. Não há soluções oficiais das provas. Não encontrei pesos nem nota mínima do teste.
- **RAS**: não há soluções oficiais dos testes. Não há provas de 2024/25 nem de 2025/26. A data do teste está por confirmar.
- **Todas**: as resoluções incluídas são **propostas** justificadas pelos diapositivos. Quando o conteúdo vem de fora das fontes, está marcado como "CONHECIMENTO COMPLEMENTAR".

# C. Plano resumido

| Dia | ESR | DAA | RAS |
|---|---|---|---|
| Seg 7 | 15:00–16:30 mapa, contas, multicast, V/F | 16:50–18:00 formato, G4 real, V/F | 19:00–19:45 âmbito, RF/RNF, Observer |
| Ter 8 | Paradigmas, BitTorrent, DASH/CDN, esquema multicast | Preparação de dados, métricas | — |
| Qua 9 | Streaming, VoIP, RTP/RTCP | Regressão, árvores, ensembles | — |
| Qui 10 | SIP, SCTP, QUIC, HTTP/3 | RNA, SVM, clustering | — |
| Sex 11 | AA1–AA4 completas sem consulta | G4 de 3 provas; reforço | — |
| Sáb 12 | Simulação de 2 h | Hiperparâmetros, fórmulas | — |
| Dom 13 | Revisão rápida e erros | Leitura leve | — |
| Seg 14 | **EXAME 17:00** | (opcional, leve) | — |
| Ter 15 | — | Simulação de 3 h (X6) e revisão | — |
| Qua 16 | — | **EXAME 09:00** | À tarde: requisitos |
| Qui 17 | — | — | V/F reais, hotel, Observer, arquitetura |
| Sex 18 | — | — | Revisão; **TESTE 16:00** |

Os dias 8–18 são **sugestões**: não indicaste disponibilidade para esses dias.

# D. Como estão feitos os materiais

- **Formatos**:
    - **HTML**: índice lateral, secções que recolhem e expandem (clica no título) e **soluções escondidas**, com botões "mostrar/esconder";
    - **PDF**: paginado, com número de página e índice;
    - **DOCX**: editável no Word;
    - **Markdown**: fontes em `_build/src/`.
- **Etiquetas**:
    - **ESSENCIAL**, **IMPORTANTE** e **COMPLEMENTAR** indicam a prioridade;
    - **EXPLÍCITO NAS FONTES**, **PADRÃO OBSERVADO**, **INFERÊNCIA** e **CONHECIMENTO COMPLEMENTAR** indicam a origem de cada afirmação.
- **Citações**: códigos curtos (S1, X3, PL2…) com página, definidos na secção A2 de cada dossier.
- **Privacidade**: os PDFs do StuDocu têm identificação de terceiros, que **não** foi reproduzida.
- **Regenerar**: `python _build/build.py` (precisa da biblioteca `markdown`, do Chrome e do Word).
