# MEI Studiorum

Material de estudo do 1.º semestre do Mestrado em Engenharia Informática (UMinho):

- **ESR**: Engenharia de Serviços em Rede
- **DAA**: Dados e Aprendizagem Automática
- **RAS**: Requisitos e Arquiteturas de Software
- **EG**: Engenharia Gramatical

Há **jogos de treino** para a prova, **guias de estudo** com a matéria e **análise das provas** dos anos anteriores.

> **Começa aqui:** descarrega o repositório e abre o [`index.html`](index.html) no browser. É a página principal, com links para tudo.

## Como abrir

1. No GitHub, carrega em **Code → Download ZIP** e descomprime, ou faz:
   ```
   git clone https://github.com/PatzCM/MEI_Studiorum.git
   ```
2. Abre o `index.html` (na raiz) no browser, com duplo clique.

O GitHub mostra os PDF diretamente, mas **não corre os ficheiros HTML** (os jogos e os guias navegáveis). Esses têm de ser abertos a partir da tua cópia. Funcionam sem internet.

## Jogos de treino

| Jogo | Onde está | O que treina |
|---|---|---|
| **ESR Arcade** | [`1st-Semester/ESR/ESR Arcade.html`](1st-Semester/ESR/ESR%20Arcade.html) | V/F relâmpago, contas infinitas (cliente-servidor vs P2P, playout, RTCP, PCM, VoIP, FEC), laboratório de multicast (IGMP/PIM), flashcards, boss, cheatsheet |
| **DAA Arcade** | [`1st-Semester/DAA/DAA Arcade.html`](1st-Semester/DAA/DAA%20Arcade.html) | V/F dos G3/G5 das provas, lacunas do G1, contas (matriz de confusão, Gini, MAE/MSE/RMSE, Q-learning…), flashcards dos G2, boss G5, cheatsheet |
| **RAS Arcade** | [`1st-Semester/RAS/RAS Arcade.html`](1st-Semester/RAS/RAS%20Arcade.html) | Casos práticos no formato do teste (cenário + alíneas, resposta modelo, pontos-chave), clínica de requisitos, decisões rápidas (Strategy, Observer, Circuit Breaker, princípios, trade-offs), aquecimento V/F, teste simulado de 100 min, folha A4, cheatsheet |
| **EG Arcade** | [`1st-Semester/EG/EG Arcade.html`](1st-Semester/EG/EG%20Arcade.html) | Gramáticas de atributos e transformações de AST em Lark no formato do teste, escolha múltipla (provas reais e novas), caça ao bug, exercícios infinitos (slicing, FIRST/FOLLOW, intervalos…), V/F, teste simulado de 2 h, cheatsheet |

- Cada jogo é **um único ficheiro HTML**: não precisas de instalar nada nem de ter conta.
- O progresso (XP, níveis, flashcards, recordes) fica no `localStorage` **desse browser**. Mudar de browser ou de computador começa do zero.
- Uma ronda demora 3 a 5 minutos. A meta diária é 200 XP.

## Matéria por disciplina

| Disciplina | Guia de estudo | Análise de provas | Revisão rápida |
|---|---|---|---|
| ESR | [HTML](1st-Semester/ESR/ESR_STUDY_GUIDE.html) · [PDF](1st-Semester/ESR/ESR_STUDY_GUIDE.pdf) · [DOCX](1st-Semester/ESR/ESR_STUDY_GUIDE.docx) · [Markdown](1st-Semester/ESR/ESR%20Guia%20de%20estudo.md) | [PDF](1st-Semester/ESR/ESR_EXAM_ANALYSIS.pdf) | [PDF](1st-Semester/ESR/ESR_QUICK_REVISION.pdf) |
| DAA | [HTML](1st-Semester/DAA/DAA_STUDY_GUIDE.html) · [PDF](1st-Semester/DAA/DAA_STUDY_GUIDE.pdf) · [DOCX](1st-Semester/DAA/DAA_STUDY_GUIDE.docx) | [PDF](1st-Semester/DAA/DAA_EXAM_ANALYSIS.pdf) | [PDF](1st-Semester/DAA/DAA_QUICK_REVISION.pdf) |
| RAS | [HTML](1st-Semester/RAS/RAS_STUDY_GUIDE.html) · [PDF](1st-Semester/RAS/RAS_STUDY_GUIDE.pdf) · [DOCX](1st-Semester/RAS/RAS_STUDY_GUIDE.docx) | [PDF](1st-Semester/RAS/RAS_EXAM_ANALYSIS.pdf) | [PDF](1st-Semester/RAS/RAS_QUICK_REVISION.pdf) |
| EG | [HTML](1st-Semester/EG/EG_STUDY_GUIDE.html) · [PDF](1st-Semester/EG/EG_STUDY_GUIDE.pdf) · [DOCX](1st-Semester/EG/EG_STUDY_GUIDE.docx) | [PDF](1st-Semester/EG/EG_EXAM_ANALYSIS.pdf) | [PDF](1st-Semester/EG/EG_QUICK_REVISION.pdf) |

Os guias têm todos as mesmas partes:

- **A**: orientação e formato da prova;
- **B**: explicação da matéria;
- **C**: práticas e método;
- **D**: análise de provas;
- **E**: preparação ativa, com as soluções escondidas;
- **F**: revisão rápida.

Documentos comuns a ESR, DAA e RAS, em [`1st-Semester/`](1st-Semester/README.md):

- [plano de estudo por sessões](1st-Semester/study_plan.md);
- [visão geral](1st-Semester/STUDY_OVERVIEW.pdf);
- [inventário das fontes](1st-Semester/source_inventory.md).

## Como estudar (sugestão)

1. Lê a secção **A** do guia da disciplina para perceberes o formato da prova.
2. Estuda por tema no guia (**B**) e treina logo no jogo: V/F, contas e laboratório.
3. Faz os flashcards de desenvolvimento. Escreve a resposta antes de a ver.
4. Na véspera: revisão rápida (PDF), cheatsheet do jogo e boss.

Usa blocos de **25 a 45 minutos** com **5 a 10 minutos de pausa**.

## Estrutura

```
MEI_Studiorum/
├── index.html                 página principal (abrir no browser)
├── README.md                  este ficheiro
└── 1st-Semester/
    ├── README.html / .md      página do semestre e sessões de orientação
    ├── study_plan.*           plano de estudo por sessões
    ├── STUDY_OVERVIEW.*       visão geral de ESR, DAA e RAS
    ├── source_inventory.*     lista das fontes usadas
    ├── ESR/                   ESR Arcade.html, guias, análise de provas, revisão
    ├── DAA/                   DAA Arcade.html, guias, análise de provas, revisão
    ├── RAS/                   RAS Arcade.html, guias, análise de provas, revisão
    ├── EG/                    EG Arcade.html, guias, análise de provas, revisão
    └── _build/                gera os guias (build.py + src/*.md)
```

Para regenerar os guias, corre `python 1st-Semester/_build/build.py`. Precisa da biblioteca `markdown`, do Chrome ou Chromium, e do Word ou, fora do Windows, do LibreOffice. Os jogos são HTML independentes e não passam pelo build.

## Avisos

- Este material é de estudantes e **não é oficial**.
- As provas dos anos anteriores não têm resolução: as respostas foram escritas a partir dos slides, das PL e das fichas.
- Quando uma resposta não está nas fontes, aparece marcada como **incerta**. As contradições entre slides estão na cheatsheet de cada jogo.
- Os enunciados, slides e fichas dos docentes **não estão neste repositório**.
