# A. Orientação

!!! obj "O que este dossier te dá"
    - O **âmbito real** de RAS, tal como as fontes o mostram: requisitos (ESR, escrita, levantamento, modelação UML) e arquitetura (riscos, táticas, padrões de conceção, estilos, refatoração).
    - O formato estável dos testes (2022 e 2024): **V/F com desconto + um caso prático** que pede user stories, RNF, arquitetura, o padrão Observer e diagramas UML.
    - Perguntas reais com propostas de resposta, separadas das perguntas.

## A1. Informação da prova

| Item | Valor | Origem |
|---|---|---|
| Data | **Sexta-feira, 18/12/2026, 16:00–19:00** | Indicada por ti |
| Classificação | Componentes **t** (teste/exame) e **p** (projeto). **Nota final = min((t+p)/2, t+2)**. Para aprovar: **t ≥ 9,00**, **p ≥ 10,00** e nota final ≥ 9,50 | {{EXP}} [S0, p. 8] |
| Projeto | 3 fases; p = 0,375·p1 + 0,375·p2 + 0,25·p3; apresentações de 11 a 15 de janeiro | {{EXP}} [S0, p. 9] |
| Formato do teste | Parte 1: V/F em grupos de 5 afirmações, com **+/− por resposta** e mínimo 0 por pergunta. Parte 2: **caso prático** (user stories, RNF, arquitetura, padrão Observer em UML, diagrama de sequência ou de atividades) | {{PAD}} em 3 provas [X1, X2, X3] |

!!! conf "A data do teste não coincide entre as fontes"
    - Os diapositivos de apresentação de 26/27 dizem "**Test Dec 16; Exam Jan 20 (both to be confirmed)**" [S0, p. 8].
    - Tu indicaste **18/12/2026, 16:00–19:00**.
    - Mantive a tua data no plano. **Confirma no e-learning ou junto da equipa docente** qual está certa.

## A2. Códigos das fontes

| Código | Ficheiro (pasta `RAS/`) |
|---|---|
| S0 | `PPTX Teoricas/RAS-slidesEN-0-Presentation-2627.pdf` |
| S1–S6 | `…-1-SoftwareEng`, `-2-REQ-Requirements`, `-3-REQ-RequirementsEng`, `-4-REQ-Writing`, `-5-REQ-Elicitation`, `-6-REQ-Modelling` |
| S7–S12 | `…-7-ARCH-IntroSwArch`, `-8-ARCH-Risks`, `-9-ARCH-Tactics`, `-10-ARCH-Patterns`, `-11-ARCH-Styles`, `-12-ARCH-Refactoring` |
| X1 | `RAS-testes-2021-2022.pdf`: teste de 07/01/2022 |
| X2 | `RAS-testes-2021-2022.pdf`: exame de 28/01/2022 |
| X3 | `teste-RAS-2024.pdf`: teste de 03/01/2024 (ano letivo 2023/24) |
| L | `Manual_JMF.pdf`: livro *Requirements in Engineering Projects* (Fernandes & Machado). A cópia em `TP2/Springer-…-jmf.pdf` é praticamente igual |
| SOL | `solucoes-dos-exercicios.pdf`: soluções dos exercícios do livro (cópia descarregada do StuDocu) |
| G | `TP2/Guia — Requisitos Derivados (PT).pdf` e os exemplos de casos de uso do projeto **PictuRAS** |
| R | `Materia_RAS.pdf`, `RASpartaEstaCadeira.pdf`, `resolucoes-de-engenharia-de-requisitos.pdf`, `RAS.zip` / `Resumos.zip`: resumos de alunos (secundários) |

!!! miss "O que não encontrei ou não pude confirmar"
    - **Microserviços** aparecem nos testes (X3, Q6 e Q7c), mas **não** nos diapositivos 7–12 de 26/27. As respostas sobre microserviços usam conhecimento complementar {{COMP}}.
    - Não há soluções oficiais dos testes. As propostas em E indicam o **grau de confiança**.
    - Não há teste de 2024/25 nem de 2025/26 na pasta.

## A3. Mapa global

<figure>
<svg width="720" height="250" viewBox="0 0 720 250" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial" font-size="12">
<rect x="10" y="10" width="345" height="230" rx="10" fill="#eef4ff" stroke="#1f5fbf" stroke-width="2"/>
<text x="25" y="35" font-weight="bold" font-size="14" fill="#1f5fbf">PARTE I · Requisitos</text>
<text x="25" y="60">S1 Engenharia de software (SWEBOK, processos)</text>
<text x="25" y="82">S2 Requisitos: RF vs RNF, utilizador vs sistema</text>
<text x="25" y="104">S3 Engenharia de requisitos: 7 atividades</text>
<text x="25" y="126">S4 Escrita: user stories, ambiguidade</text>
<text x="25" y="148">S5 Levantamento: stakeholders, técnicas</text>
<text x="25" y="170">S6 Modelação UML: domínio, casos de uso,</text>
<text x="40" y="188">classes, sequência, estados, atividades</text>
<text x="25" y="215" fill="#555">Livro L + soluções SOL · projeto PictuRAS (G)</text>
<rect x="365" y="10" width="345" height="230" rx="10" fill="#fff3ea" stroke="#b5470b" stroke-width="2"/>
<text x="380" y="35" font-weight="bold" font-size="14" fill="#b5470b">PARTE II · Arquitetura</text>
<text x="380" y="60">S7 Introdução: definição, coesão/acoplamento</text>
<text x="380" y="82">S8 Riscos: abordagem orientada ao risco</text>
<text x="380" y="104">S9 Táticas: disponibilidade, desempenho…</text>
<text x="380" y="126">S10 Padrões: Strategy, Observer, Decorator</text>
<text x="380" y="148">S11 Estilos: camadas, pipe &amp; filter, pub-sub,</text>
<text x="395" y="166">cliente-servidor/N-tier, P2P, map-reduce…</text>
<text x="380" y="188">S12 Refatoração: code smells, Extract Method…</text>
<text x="380" y="215" fill="#555">Fairbanks (Just Enough SW Architecture)</text>
</svg>
<figcaption>O âmbito real de RAS, de acordo com os 13 conjuntos de diapositivos de 26/27.</figcaption>
</figure>

| Tema | Prioridade | Evidência |
|---|---|---|
| RF vs RNF, implícito/explícito, categorias de RNF | {{E}} | V/F em X1, X2 e X3; Q7b em X3 |
| Escrita de requisitos e **user stories** | {{E}} | X1 Q14; X2 Q14; X3 Q7a |
| **Padrão Observer**: UML de classes e de sequência | {{E}} | X1 Q12 e Q16; X2 Q16; X3 Q5, Q7e e Q7f |
| Arquitetura: definição, coesão/acoplamento, RF vs atributos de qualidade | {{E}} | X1 Q9; X2 Q9; X3 Q4 |
| Levantamento (técnicas, stakeholders, entrevistas) | {{E}} | X1 Q6; X2 Q6–Q7; X3 Q3 |
| Engenharia de requisitos (7 atividades) | {{I}} | X1 Q5; X2 Q5 |
| Modelação: modelo de domínio, diagrama de atividades | {{I}} | X1 Q8 e Q15; X2 Q8 e Q15 |
| Riscos | {{I}} | X1 Q10 |
| Estilos arquiteturais e microserviços vs camadas | {{I}} | X1 Q13; X3 Q6, Q7c e Q7d |
| Táticas, Strategy, Decorator, refatoração | {{C}} | Nos diapositivos, sem pergunta direta nos testes encontrados |

## A4. Como estudar hoje (19:00–19:45)

| Hora | Tarefa | Saída |
|---|---|---|
| 19:00–19:10 | Ler A1, A3 e D (formato e padrões) | Saber o que cai |
| 19:10–19:25 | B2 (requisitos) e B4 (escrita): RF/RNF, user stories | Conseguir classificar requisitos |
| 19:25–19:40 | B11 (Observer) e fazer o diagrama de E3.2 à mão | Um diagrama de classes Observer |
| 19:40–19:45 | Anotar as dúvidas e o tema da próxima sessão | Lista curta |

# B. Explicação por tema

!!! obj "Objetivos da parte B"
    Conseguir decidir V/F em afirmações sobre requisitos e arquitetura, escrever requisitos bem formados e desenhar Observer e UML.

## B1. Engenharia de software [S1] {{C}}

- **Software**: intangível e não se desgasta (mas degrada-se com as alterações).
- **Tipos**: embutido, por medida (*tailor-made*) e produto. Também se distingue software de sistema de software de aplicação.
- **Domínio do problema vs domínio da solução**: os requisitos pertencem ao **domínio do problema**.
- **SWEBOK**: 15 áreas de conhecimento, entre elas a **engenharia de requisitos** (X2 Q5: V).
- **Modelos de processo**: cascata, V, incremental-iterativo, transformacional, espiral.

## B2. Requisitos [S2] {{E}}

!!! def "Requisito (IEEE 610.12) [S2]"
    1. Condição ou capacidade de que alguém precisa para resolver um problema ou atingir um objetivo.
    2. Condição ou capacidade que um sistema tem de cumprir ou possuir para satisfazer um contrato, norma ou especificação.
    3. Representação documentada de (1) ou (2).

    Os requisitos incluem as **restrições** a que o sistema está sujeito.

- **Requisitos de utilizador vs de sistema** [S2; L]:
    - de utilizador: em linguagem natural, para clientes e utilizadores, do ponto de vista do problema;
    - de sistema: detalhados, com o acordo entre o cliente e a equipa.

| | Requisito funcional (RF) | Requisito não funcional (RNF) |
|---|---|---|
| O que descreve | Uma **funcionalidade** disponibilizada aos utilizadores | **Restrições** e **atributos de qualidade** |
| Tecnologia | **Não** deve depender de questões tecnológicas | Pode impor tecnologia ("desenvolvido em C++" é uma restrição) |
| Alcance | Local (uma funcionalidade) | **Transversal**: tende a afetar todo o sistema; é **emergente** |
| Efeito nas funcionalidades | — | **Não altera a essência** das funcionalidades |
| Arquitetura | Não a determina | É **crucial** para a arquitetura |
| Relações | O conjunto deve ser **completo** e **coerente** | Têm **interdependências** e compromissos entre si |

!!! warn "A classificação depende do observador [S2]"
    "A classificação de um requisito como funcional ou não funcional depende do ponto de vista do observador." Por isso X1 Q2, "pode ser classificado como RNF por uma pessoa diferente", é **V**.

!!! def "Implícito vs explícito [S2; R]"
    - **Implícito**: incluído pela **equipa de desenvolvimento**, com base no conhecimento do domínio, **sem ter sido pedido** pelas partes interessadas.
    - **Explícito**: **pedido** pelos clientes **e** representado na documentação.

    Armadilhas (X1, X2):

    - "Implícito se for incluído na documentação pelos engenheiros" é **F**: o que o define é *não ter sido pedido*.
    - "Explícito se foi pedido mas não está documentado" é **F**.

- **Categorias de RNF** [S2]:
    - **Sommerville**: de **produto**, **organizacionais** e **externos**.
    - **Robertson**: aparência (*look and feel*), **usabilidade**, desempenho, **operacionais**, manutenção e suporte, segurança, **culturais e políticos**, **legais**.
- **Exemplos de categorias que já saíram** [X1, X2]:
    - **usabilidade**: facilidade de **uso e de aprendizagem**, e **não** de manutenção;
    - **disponibilidade**: fração do tempo em que o sistema está operacional, e **não** o tempo de manutenção ou de entrega;
    - **segurança**: confidencialidade, integridade e disponibilidade;
    - **operacionais**: o **ambiente ou contexto** em que o sistema funciona, e não a tecnologia de construção;
    - **legais**: conformidade com leis e normas (podem envolver juristas);
    - **culturais**: críticos em produtos vendidos em vários países.
- **Manutenção** [S2]: preventiva, corretiva, perfectiva e adaptativa.

## B3. Engenharia de requisitos [S3] {{I}}

- **Objetivo**: compreender **o problema**, ou seja **o quê** e não **o como**. Estabelece a comunicação entre quem tem o problema e quem constrói a solução.
- **7 atividades** [S3] (X2 Q5: V):
    1. **iniciação** (*inception*);
    2. **levantamento** (*elicitation*);
    3. **elaboração**;
    4. **negociação**;
    5. **documentação**;
    6. **validação**;
    7. **gestão**.
- **Dificuldades**: os utilizadores não sabem exprimir as necessidades; usam terminologia diferente; os requisitos mudam (cerca de 30 %).
- **Janela de Johari**: o que é conhecido e desconhecido de cada parte.

!!! warn "Afirmações absolutas são falsas (X1 Q5)"
    - "Aplica-se **exclusivamente** em engenharia de software" é F: é **multidisciplinar** e pertence à engenharia de sistemas.
    - "**Garante** que todos os requisitos serão conhecidos" é F: **procura** garantir.
    - "Está focada na **solução**" é F: está focada no **problema**.

!!! ex "Qual atividade faltou? [SOL, Exerc. 4.6]"
    - Atividades realizadas: questionário (levantamento), documento (documentação), protótipo apresentado aos gestores (validação).
    - **Omitidas: elaboração e negociação.**

## B4. Escrita de requisitos [S4; G] {{E}}

!!! def "Formatos padronizados [S4]"
    - **Requisito de utilizador**: sujeito + verbo + objeto (+ condição / critério de teste).
    - **User story**: **"Como ‹tipo de utilizador›, quero ‹objetivo› para ‹razão›"**.
    - **Requisito de sistema** (padrão do guia do projeto, G): "O sistema deve ‹verbo› ‹objeto› [quando ‹condição›] [em ‹critério›]".

!!! key "Regras de boa escrita [S4]"
    - Frases **curtas**, na **afirmativa** e na **voz ativa**.
    - **Vocabulário limitado** e consistente: **sem sinónimos**. O motivo é a uniformização e o processamento automático (X1 Q7).
    - Evitar:
        - **ambiguidade** (homonímia, polissemia, pronomes, "e/ou");
        - **termos vagos** ("rápido", "fácil", "gradualmente"), que se substituem por critérios **verificáveis**;
        - **requisitos múltiplos** numa frase: as conjunções (FANBOYS: *for, and, nor, but, or, yet, so*) denunciam-nos;
        - **design** dentro do requisito ("através de uma app instalada", "por email", "em XForms");
        - planos de projeto.

**Os 5 testes de qualidade do guia do projeto** [G]:

| Teste | Pergunta | Se falhar |
|---|---|---|
| Atómico | Diz só uma coisa? | "e", "ou" → separa em dois |
| Verificável | Consigo escrever um teste que passa ou falha? | Falta um valor |
| Inequívoco | Duas pessoas leriam o mesmo? | Tira as palavras vagas |
| Sem solução técnica | Diz *o quê* e não *como*? | "Usar FFmpeg" é design |
| Rastreável | Sei de onde veio? | Volta ao caso de uso |

!!! ex "Reescrever para tornar verificável [SOL, Exerc. 7.3, 7.5, 7.6]"
    - "O sistema deve ser fácil de usar por pessoas treinadas" → "Uma pessoa com **5 h de formação** deve usar **80 %** das funcionalidades básicas."
    - "O nível da água deve subir **gradualmente**" é ambíguo e não verificável → "entre **2 e 4 mm/min**".
    - "Só pode falhar uma vez por mês" → exprimir em **disponibilidade** (ex.: 360 dias/ano).
    - "Comunicar com o motorista **por telemóvel**" é uma restrição de design → "comunicar com o motorista em **≤ 5 s**".

## B5. Levantamento de requisitos [S5] {{E}}

- **Stakeholder** (parte interessada): qualquer pessoa ou organização com interesse ou influência no sistema. Recomenda-se identificar pelo menos 6.
- Inclui os **stakeholders negativos**, que são **contra** o sistema. Também devem ser considerados (X3 Q3: V).
- **Utilizador / cliente / comprador** (*user / client / customer*): papéis diferentes.
- **Técnicas** [S5]:
    - **individuais**: **entrevistas**, questionários (*surveys*), introspeção;
    - **em grupo**: **brainstorming** (5–12 pessoas), workshops;
    - **baseadas em artefactos**: análise do domínio, **protótipos**, personas;
    - **observação / etnografia**.
- **Não existe uma técnica "principal"**: combinam-se várias consoante o contexto (X3 Q3; SOL 5.4).
- **Entrevistas**:
    - podem ter perguntas pré-definidas (estruturadas) e podem ser conduzidas por **duas pessoas**;
    - devem ser **preparadas e regradas**;
    - **gravar** só com consentimento e não é obrigatório.
    - Para produtos de massa sem utilizadores conhecidos, preferem-se questionários e personas {{INF}}.
- **Questionários**: evitar perguntas **enviesadas**, termos ambíguos ("normalmente"), opções incompletas ou sobrepostas e perguntas duplas ("…e…") [SOL, Exerc. 5.6].
- **Observação**: revela as situações **típicas e atípicas** [SOL, Exerc. 5.1, 5.3].

!!! warn "Fronteiras entre atividades (V/F frequentes)"
    - O levantamento **não inclui, em sentido estrito**, a **negociação** nem a **documentação**, que são atividades próprias (X3 Q3).
    - O levantamento **inclui** a identificação dos stakeholders e o estudo do **domínio do problema**.
    - O levantamento pode ocorrer **ao longo de todo o ciclo de vida**, e não só no início (X1 Q6; X2 Q6).

## B6. Negociação e priorização {{C}}

- **Posturas numa negociação** [SOL, Exerc. 6.5]: inação, competição, acomodação, **colaboração** (ganha-ganha) e compromisso.
- **AHP**: comparação par a par, normalização por colunas, soma por linhas e ponderação de critérios. Há um exemplo completo em [SOL, Exerc. 6.3].
- O projeto usa as prioridades "Deve / Deveria / Poderia ter", ao estilo MoSCoW [G].

## B7. Modelação UML [S6] {{I}}

- **Modelo de domínio**: identifica e relaciona os **conceitos do domínio**, ou seja o **vocabulário**, os conceitos e o âmbito. Exprime "**verdades duradouras**" sobre o domínio. **Não** descreve a arquitetura genérica dos sistemas (X1 Q8; X2 Q8).
- **Casos de uso**: atores e objetivos. **Sem decomposição funcional**: um caso de uso é um objetivo do ator e não um passo interno.
    - A especificação textual do projeto inclui: ator, pré-condições, fluxo principal, fluxos alternativos e exceções, pós-condições, regras de negócio, assunções [G].
- **Classes**: estrutura (atributos, métodos, associações, herança, interfaces).
- **Sequência**: troca de mensagens no tempo (linhas de vida, mensagens síncronas e assíncronas, fragmentos `loop`, `alt`, `opt`).
- **Estados**: ciclo de vida de um objeto.
- **Atividades**: fluxo de trabalho, com nó inicial e final, ações, **decisão e fusão** (losango), **fork e join** (barra, para paralelismo) e **swimlanes**.

!!! ex "Pequeno-almoço com paralelismo (X1 Q15): estrutura da solução"
    1. **Início → fork** em dois ramos paralelos:
        - **ramo do chá**: aquecer o chá → decisão leite ou açúcar → fusão;
        - **ramo do pão**: decisão "pão fresco?" → (não) tostar / (sim) não tostar → fusão → um fork para fiambre e/ou queijo, ou uma decisão com três opções (só queijo, só fiambre, ambos) → fusão.
    2. **Join** dos dois ramos.
    3. **Fork**: beber o chá ∥ comer o pão.
    4. **Join** → lavar a louça → secar a louça → fim.

    Proposta minha {{INF}}. Usa *fork/join* para o paralelismo e *decisão/fusão* para as escolhas.

## B8. Introdução à arquitetura de software [S7] {{E}}

!!! def "Arquitetura [S7]"
    - É a **organização fundamental** do sistema: **componentes**, as suas **relações** e os **princípios** que guiam a conceção e a evolução (IEEE 1471).
    - Também é descrita como a visão de alto nível da estrutura e do comportamento **externamente visível** (Clements).

!!! key "Ideias que caem em V/F [S7]"
    - **Os RF não determinam a arquitetura**. A arquitetura é **ortogonal à funcionalidade**: é condicionada sobretudo pelos **atributos de qualidade** (RNF).
        - "Fortemente condicionada pelos RF" é **F** (X1 Q9; X3 Q4).
        - "Fortemente condicionada pela **quantidade** de RF" é **F**.
    - **Boa arquitetura**: **alta coesão** e **baixo acoplamento**. Por isso "baixa coesão" e "maximizar o acoplamento" são **F** (X3 Q4).
    - **Quando a arquitetura importa mais**:
        - espaço de soluções **pequeno** (difícil acertar);
        - risco de falha **elevado**;
        - atributos de qualidade **difíceis**;
        - domínio **novo**.
    - **Big ball of mud**: sem estrutura evidente.
    - **Arquiteturas presumptivas vs de referência**: a solução dominante num domínio vs um modelo normativo.

## B9. Riscos [S8] {{I}}

- **Abordagem orientada ao risco**, em 3 passos:
    1. identificar e **priorizar** os riscos;
    2. escolher e aplicar **técnicas** para os reduzir;
    3. avaliar.
- **Risco = probabilidade × impacto**. Não é a divisão de um pelo outro (X1 Q10: F), e não são "inversamente proporcionais".
- Os riscos devem ser escritos como **cenários de falha testáveis**.
- **Esforço de arquitetura proporcional ao risco**:
    - com risco baixo, pouca análise basta;
    - uma equipa familiarizada com o domínio tem menos risco, e portanto menos esforço.
- **Riscos de gestão de projeto vs de engenharia de software**: só os segundos são tratados pela arquitetura.
- **Quanto desenho antecipado**: NDUF (nenhum), **LDUF** (*little*, o suficiente), BDUF (*big*). Fairbanks defende "just enough".

## B10. Táticas [S9] {{C}}

- **Tática**: uma decisão de conceção que influencia **um** atributo de qualidade.
- **Disponibilidade** = MTBF / (MTBF + MTTR).
    - **Falha** (*failure*) é o desvio observável do comportamento; **falta** (*fault*) é a sua causa.
    - **Deteção**: ping/echo, **heartbeat**, exceções.
    - **Recuperação**: votação, **redundância ativa e passiva**, checkpoint.
    - **Prevenção**: retirar de serviço, transações, monitor de processos.
- **Desempenho**:
    - reduzir a procura: eficiência, overhead (em troca de modificabilidade), taxa de eventos, amostragem;
    - gerir recursos: **concorrência**, **réplicas / caching**, mais recursos (em troca de custo);
    - arbitragem (escalonamento).
- **Outras táticas**: modificabilidade, segurança, testabilidade, usabilidade.

## B11. Padrões de conceção [S10] {{E}}

!!! def "Padrão [S10]"
    - Uma **solução genérica e comprovada** para um **problema recorrente** num **contexto**.
    - Permite **reutilizar experiência**, mais do que código. A origem é Alexander (1977).
    - Níveis: estilos arquiteturais (sistema), padrões de conceção, padrões de código.
    - Tipos: **criacionais**, **estruturais**, **comportamentais**.
    - **Não** é um conjunto de classes reutilizáveis, **não** é específico de uma linguagem e **não** é perfeito para todos os problemas (X1 Q11).

!!! conf "Classificação do Strategy"
    Os diapositivos [S10] classificam **Strategy como estrutural**. No catálogo GoF (Gamma et al.), o Strategy é **comportamental** {{COMP}}. Se te perguntarem, refere a classificação GoF e indica que o diapositivo diz outra coisa.

**Princípios de conceção OO** [S10]:

1. **Identifica o que varia e separa-o do que se mantém.**
2. **Programa para uma interface, não para a implementação.**
3. **Prefere composição a herança.**
4. **Aberto/fechado**: aberto à extensão, fechado à modificação.

| Padrão | Problema | Solução |
|---|---|---|
| **Strategy** | Comportamentos que variam entre subclasses, como `fly()` e `quack()` nos patos | Encapsular uma **família de algoritmos** intermutáveis atrás de uma interface; o objeto **delega** |
| **Observer** | Vários objetos dependentes têm de ser atualizados quando outro muda (estação meteorológica → displays) | Dependência **um-para-muitos**: quando o *Subject* muda, **notifica** automaticamente todos os *Observers* registados |
| **Decorator** | Explosão de subclasses (café + condimentos) | **Envolver** o objeto para lhe acrescentar responsabilidades **dinamicamente** (alternativa à herança) |

<figure>
<svg width="700" height="260" viewBox="0 0 700 260" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial" font-size="12">
<rect x="20" y="20" width="230" height="90" fill="#fff" stroke="#1f5fbf" stroke-width="2"/>
<text x="60" y="38" font-style="italic" font-weight="bold">«interface» Subject</text>
<line x1="20" y1="45" x2="250" y2="45" stroke="#1f5fbf"/>
<text x="28" y="64">+ registerObserver(o: Observer)</text>
<text x="28" y="82">+ removeObserver(o: Observer)</text>
<text x="28" y="100">+ notifyObservers()</text>
<rect x="430" y="20" width="230" height="56" fill="#fff" stroke="#1d7a46" stroke-width="2"/>
<text x="470" y="38" font-style="italic" font-weight="bold">«interface» Observer</text>
<line x1="430" y1="45" x2="660" y2="45" stroke="#1d7a46"/>
<text x="438" y="66">+ update(dados)</text>
<rect x="20" y="160" width="230" height="90" fill="#eef4ff" stroke="#1f5fbf" stroke-width="2"/>
<text x="70" y="178" font-weight="bold">ConcreteSubject</text>
<line x1="20" y1="185" x2="250" y2="185" stroke="#1f5fbf"/>
<text x="28" y="203">- observers: List&lt;Observer&gt;</text>
<text x="28" y="221">- state</text>
<text x="28" y="239">+ getState() · setState(s) → notify</text>
<rect x="430" y="160" width="230" height="72" fill="#ecf8f1" stroke="#1d7a46" stroke-width="2"/>
<text x="480" y="178" font-weight="bold">ConcreteObserver</text>
<line x1="430" y1="185" x2="660" y2="185" stroke="#1d7a46"/>
<text x="438" y="203">- subject: Subject (opcional)</text>
<text x="438" y="221">+ update(dados)</text>
<line x1="135" y1="160" x2="135" y2="112" stroke="#333" stroke-dasharray="5 3"/><polygon points="128,112 142,112 135,100" fill="#fff" stroke="#333"/>
<line x1="545" y1="160" x2="545" y2="78" stroke="#333" stroke-dasharray="5 3"/><polygon points="538,78 552,78 545,66" fill="#fff" stroke="#333"/>
<line x1="250" y1="200" x2="430" y2="60" stroke="#333"/><text x="300" y="118">observers  0..*</text>
<polygon points="430,60 418,62 424,70" fill="#333"/>
</svg>
<figcaption>Estrutura do Observer [S10, p. 26]. As setas tracejadas com triângulo representam a realização de interfaces; a seta cheia é a associação Subject → Observers (0..*). Os nomes dos métodos seguem o livro Head First (Freeman et al.).</figcaption>
</figure>

!!! warn "V/F sobre o Observer (X1 Q12; X3 Q5)"
    | Afirmação | Resposta | Porquê |
    |---|---|---|
    | "Delega a funcionalidade variável de visualização para os observadores" | **V** | As vistas (displays) são o que varia [S10] |
    | "O Subject é notificado quando o estado de um observador muda" | **F** | É ao contrário: os observadores são notificados quando o Subject muda |
    | "Mantém uma lista **fixa** de dependentes" / "especifica estaticamente os observadores" | **F** | O registo é **dinâmico** |
    | "Suporta o princípio da **baixa coesão**" | **F** | Promove o **baixo acoplamento** |
    | "Usa **push** de informação" | **V** em geral | Há também a variante *pull* |
    | "Tem apenas uma interface" | **F** | Tem duas, Subject e Observer |

## B12. Estilos arquiteturais [S11] {{I}}

- **Estilo**: tipos de componentes, tipos de **conectores**, topologia e **restrições semânticas**. As restrições **limitam o espaço de conceção**, que é precisamente o objetivo.
    - **Platónico** (o ideal dos livros) vs **encarnado** (*embodied*, o real, que viola restrições).
- **Padrão vs estilo**:
    - os padrões são de escala **menor** e podem coexistir vários no mesmo sistema;
    - normalmente há **um estilo dominante**.

| Estilo | Ideia | Atributos promovidos e notas |
|---|---|---|
| **Camadas** (*layered*) | Cada camada usa a de baixo; é uma "máquina virtual" para a de cima. Formam um DAG | **Modificabilidade, portabilidade, reutilização**. Na prática há saltos de camadas; os callbacks permitem comunicar para cima |
| **Big ball of mud** | Sem estrutura; dados quase globais | Má manutenção; por vezes é "suficiente" |
| **Pipe & filter** | Filtros transformam dados de forma **incremental**; os pipes transportam **numa direção, sem alterar, em ordem** | Concorrência; os filtros **não partilham estado** (ex.: `cat f.txt \| grep … \| cut …`) |
| **Batch-sequencial** | Cada etapa **termina** antes da seguinte, normalmente com ficheiros | Grão grosso, latência alta, sem concorrência |
| **Centrado no modelo** | Componentes independentes interagem com um **modelo central**, com vistas e controladores (MVC, Observer) | Desacoplamento, extensibilidade, estado centralizado |
| **Publish-subscribe** | Eventos através de um **barramento**; o publicador não conhece os subscritores | Desacoplamento, evolução |
| **Cliente-servidor / N-tier** | Os clientes pedem **de forma síncrona**; o servidor não conhece o cliente antes do contacto. N-tier: pedidos **numa só direção** (UI → negócio → persistência) | Responsabilidades exclusivas por tier |
| **Peer-to-peer** | Nós iguais; cada um pode ser cliente e servidor | Igualitário (vs hierárquico) |
| **Map-reduce** | Processamento de grandes volumes distribuído, com recuperação de falhas | Escala |
| Mirrored, rack, farm | Estilos de **alocação** (de infraestrutura) | — |

!!! key "Microserviços vs camadas (X3 Q6, Q7c, Q7d) {{COMP}}"
    Os diapositivos de 26/27 **não** tratam microserviços. O que se segue é conhecimento padrão.

    - **Microserviços: vantagens**:
        - serviços **pequenos e independentes**, implantáveis em separado;
        - **escalabilidade por serviço**;
        - **isolamento de falhas**: a falha de um serviço não para o sistema;
        - **heterogeneidade tecnológica**;
        - **dados descentralizados**: cada serviço tem a sua base de dados;
        - equipas autónomas.
    - **Microserviços: custos**:
        - **latência de rede**;
        - consistência distribuída;
        - complexidade operacional (monitorização, implantação);
        - exigem **baixo acoplamento** entre serviços.
    - **Argumentos para camadas (não distribuída)**:
        - simplicidade e menor custo operacional;
        - **sem latência de rede** entre módulos;
        - transações e consistência mais simples;
        - testes e implantação mais simples;
        - equipa pequena ou domínio estável.
    - Ainda é **modificável**, por separação de responsabilidades [S11].

## B13. Refatoração [S12] {{C}}

- **Refatorar**: alterar a **estrutura interna sem alterar o comportamento externo**, em **pequenos passos**. **Antes de começar**, é preciso ter testes automáticos sólidos.
- **Code smells**:
    - código duplicado;
    - método longo;
    - classe com baixa coesão;
    - lista de parâmetros longa;
    - *feature envy* (um método usa mais outra classe do que a sua);
    - dados públicos;
    - variáveis globais.
    - Famílias: *bloaters*, *OO abusers*, *change preventers*, *dispensables*, *couplers*.
- **Refatorações**:
    - **Extract Method**;
    - **Rename** (mudar o nome de variáveis e métodos);
    - **Move Method**;
    - **Replace Temp with Query**;
    - Inline Method;
    - Introduce Explaining Variable;
    - Substitute Algorithm;
    - **Extract Class** e Inline Class.
- **Exemplo** (Fowler): uma loja de vídeo com `statement()` → é preciso gerar `htmlStatement()`. Primeiro refatora-se, depois acrescenta-se a funcionalidade.

# C. Exercícios práticos e metodologia

!!! obj "Objetivos"
    Saber responder ao caso prático (Parte 2), que vale **14 valores** em X3 e cerca de 10 valores em X1/X2.

## C1. Projeto PictuRAS e teoria

| Material do projeto [G] | Teoria |
|---|---|
| Enunciado da Fase 1 (vídeo no PictuRAS, num contexto *brownfield*) | B2, B5 |
| Exercício 1: casos de uso (ator, fluxos, exceções, regras de negócio, assunções) | B7 |
| Guia da secção 4: requisitos derivados (verbos → RF; números → RNF; 5 testes de qualidade; matriz de rastreabilidade) | B4 |
| Exercícios 2 e 3: ERS com ISO/IEC 25010, alvos MVP vs produção | B2 (RNF), B4 |
| Fase 2: melhorar RNF; documentação arquitetural | B8–B12 |

## C2. Método: extrair user stories e RNF de um texto

!!! method "5 passos (X1 Q14; X2 Q14; X3 Q7a–b)"
    1. Sublinha **quem** (o ator) e **o que quer** (o verbo e o objetivo).
    2. Escreve **"Como ‹ator›, quero ‹objetivo› para ‹razão›"**. Uma story por objetivo, porque tem de ser **atómica**.
    3. **Retira o design**: "através de app", "por email", "em XForms" são **restrições** (RNF) ou decisões de solução.
    4. Classifica os RNF com nome de categoria:
        - usabilidade e cultural (línguas);
        - legal (RGPD, cartões bancários);
        - segurança;
        - desempenho;
        - operacional;
        - restrição tecnológica.
    5. Declara as **assunções** em casos omissos (o enunciado pede-o explicitamente).

## C3. Método: desenhar Observer para um caso

!!! method "4 passos (X1 Q16; X2 Q16; X3 Q7e–f)"
    1. **Quem muda de estado?** Esse é o **Subject**: preço da criptomoeda, posição GPS do autocarro, estado ou disponibilidade da reserva.
    2. **Quem quer ser avisado?** Esses são os **Observers**: investidores ou alertas, clientes móveis ou web, clientes interessados.
    3. **Desenha** as interfaces `Subject` (registar, remover, notificar) e `Observer` (`update(...)`), as classes concretas, a lista `observers` e as assinaturas completas com tipos.
    4. **Sequência**:
        - evento → `setState` → `notifyObservers()`;
        - um `loop` por cada observer, chamando `update(dados)`;
        - opcionalmente, o observer chama `getState()` (variante pull).

# D. Análise das provas anteriores

## D1. Estrutura {{EXP}}

| Prova | Parte 1 (V/F) | Parte 2 (casos) |
|---|---|---|
| X1, teste 07/01/2022 | 13 perguntas × 5 afirmações, ±0,15 (mínimo 0) = 9,75 v | Q14 user stories (subsídio escolar, 3,5 v) · Q15 diagrama de **atividades** (pequeno-almoço, 3,25 v) · Q16 **Observer** em UML (alertas de criptomoedas, 3,5 v) |
| X2, exame 28/01/2022 | 13 × 5, ±0,15 | Q14 submissão de artigos (RF de utilizador vs de sistema; RNF) · Q15 **modelo de domínio** (futebol) · Q16 **Observer** (GPS de autocarros; clientes móveis e web) |
| X3, teste 03/01/2024 | **6 × 5, ±0,2** = 6 v | Q7 (14 v), hotel F0–F8: a) user stories; b) RNF; c) 3 características dos microserviços; d) 3 argumentos para camadas; e) **Observer** (classes); f) **sequência** |

## D2. Temas por prova {{PAD}}

| Tema | X1 | X2 | X3 |
|---|---|---|---|
| Definição de requisitos | ✔ | ✔ | — |
| RF (tecnologia, implícito/explícito) | ✔ | ✔ | ✔ |
| RNF (natureza, impacto, arquitetura) | ✔ | ✔ | ✔ |
| Categorias de RNF | ✔ | ✔ | (Q7b) |
| Engenharia de requisitos | ✔ | ✔ | — |
| Levantamento | ✔ | ✔ | ✔ |
| Entrevistas | — | ✔ | — |
| Escrita | ✔ | — | (Q7a) |
| Modelo de domínio | ✔ | ✔ (Q15) | — |
| Arquitetura | ✔ | ✔ | ✔ |
| Riscos | ✔ | ? | — |
| Padrão de conceção / arquitetural | ✔ | ? | — |
| **Observer** | ✔ (V/F + Q16) | ✔ (Q16) | ✔ (V/F + Q7e/f) |
| Microserviços | — | — | ✔ |

"?" significa que a extração de X2 não mostrou as últimas perguntas de V/F, por isso não confirmei.

!!! inf "O que é provável em 2026 (hipóteses, não certezas)"
    - O **Observer** saiu em **todas** as provas encontradas, sempre em UML. É **muito provável** {{INF}}.
    - **User stories** a partir de um texto e **RNF**: em todas as provas {{INF}}.
    - Um caso prático com **arquitetura** (estilos e trade-offs) foi a novidade de 2024. Com os diapositivos de 26/27 a incluírem **estilos** e **refatoração**, pode surgir uma pergunta sobre estilos (camadas, pub-sub, cliente-servidor) {{INF}}.
    - Strategy e Decorator nunca saíram nos casos práticos, mas fazem parte dos diapositivos {{INF}}.

# E. Preparação ativa

!!! obj "Como usar"
    E1–E3 são perguntas **reais** (X1–X3). Responde primeiro sem ver e só depois consulta E4. As propostas indicam a **confiança**: alta, média ou discutível.

## E1. V/F reais (X3, 2024)

!!! exer "E1.1 · Um requisito funcional (X3 Q1)"
    - (a) Não deve depender de questões tecnológicas.
    - (b) Corresponde a uma funcionalidade a implementar para os utilizadores serem mais produtivos.
    - (c) Diz-se implícito se não tiver sido pedido pelas partes interessadas.
    - (d) Representa um aspeto obrigatório de natureza comportamental.
    - (e) Deve ser escrito tendencialmente numa linguagem formal, para ter precisão.

!!! exer "E1.2 · Os RNF (X3 Q2)"
    - (a) Não devem referir aspetos físicos (peso, tamanho).
    - (b) Podem modificar significativamente algumas funcionalidades.
    - (c) Tendem a ter impacto transversal.
    - (d) Condicionam as alternativas de arquitetura.
    - (e) Têm interdependências.

!!! exer "E1.3 · O levantamento (X3 Q3)"
    - (a) Não inclui, em sentido estrito, a negociação.
    - (b) Deve abranger todos os interessados, mesmo os que são contra.
    - (c) Deve recorrer a uma técnica principal.
    - (d) Inclui a documentação dos RF.
    - (e) Pode beneficiar da criatividade da equipa.

!!! exer "E1.4 · A arquitetura (X3 Q4)"
    - (a) É a visão de alto nível da estrutura e do comportamento externamente visível.
    - (b) Deve usar componentes com baixa coesão.
    - (c) É fortemente condicionada pela quantidade de RF.
    - (d) É crítica quando há RF de elevada complexidade algorítmica.
    - (e) Deve maximizar o acoplamento.

!!! exer "E1.5 · O padrão Observer (X3 Q5)"
    - (a) Delega a visualização variável para os observadores.
    - (b) O Subject é notificado quando um observador muda.
    - (c) Facilita a extensibilidade quando se esperam alterações nos observados.
    - (d) Suporta a baixa coesão.
    - (e) Usa uma lista fixa de dependentes.

!!! exer "E1.6 · Microserviços (X3 Q6)"
    - (a) Os serviços comunicam diretamente com outros serviços.
    - (b) Facilitam o modelo de dados por este ficar centralizado.
    - (c) São vantajosos para sistemas com elevado acoplamento e alta escalabilidade.
    - (d) Têm alta tolerância a falhas.
    - (e) Raramente têm problemas de latência.

## E2. V/F reais (X1, 2022): seleção

!!! exer "E2.1 · Seleção de X1"
    1. Os RNF incluem as categorias aparência, usabilidade e padronização. (Q3)
    2. "Disponibilidade" quantifica a fração de tempo que o sistema demora a ser mantido. (Q4)
    3. "Usabilidade" está relacionada com a facilidade de uso e de manutenção. (Q4)
    4. A escrita de requisitos deve tirar partido dos sinónimos para evitar repetição. (Q7)
    5. Um modelo de domínio descreve a arquitetura genérica dos sistemas de um domínio. (Q8)
    6. Numa abordagem orientada ao risco, o esforço de arquitetura deve ser proporcional ao risco. (Q10)
    7. O risco define-se como a probabilidade de falha dividida pelo impacto. (Q10)
    8. Um padrão de conceção é específico de uma linguagem. (Q11)
    9. Um padrão arquitetural tem implicações em toda a estrutura de um sistema. (Q13)

## E3. Casos práticos reais

!!! exer "E3.1 · Hotel (X3 Q7a–d)"
    Com base em F0–F8 (ver X3):

    - (a) escreve user stories para F1–F5;
    - (b) identifica os RNF em F1–F5;
    - (c) 3 características que resultam de adotar microserviços (F6), além da manutenção;
    - (d) 3 argumentos para mudar para camadas.

    Excertos do enunciado:

    - F1: interface em várias línguas.
    - F2: formulário em **XForms** com os dados dos hóspedes, a tipologia e o período.
    - F3: sugerir serviços adicionais se houver disponibilidade.
    - F4: cartão de crédito validado pelos mecanismos legais bancários.
    - F5: as interações posteriores são feitas por email ou telefone.
    - F6: microserviços "para facilitar a manutenção".
    - F7: notificar o cliente 48 h antes, para confirmar.
    - F8: se não confirmar, notificar todos os clientes interessados nesse tipo de quarto e nas mesmas datas.

!!! exer "E3.2 · Observer (X3 Q7e–f / X1 Q16)"
    - (a) Diagrama de classes Observer para F7–F8 do hotel, com variáveis de instância e assinaturas.
    - (b) Diagrama de sequência para F8.
    - **Variante X1**: alertas de variação de preço de criptomoedas (5/10/20 % em 10 min, 1 h ou 4 h), configuráveis por investidor.

!!! exer "E3.3 · Reescrever requisitos (X1 Q14)"
    - R1: "Um dos pais deve submeter, através de uma aplicação que se instala no telemóvel e cuja interface se adapta a esse telemóvel, o seu pedido de subsídio."
    - R3: "O número de pedidos que cada fiscal tem por processar é-lhe enviado, diariamente, por email."
    - R4: "O sistema deve permitir a edição de avaliações (…) do fiscal. O responsável camarário introduz a decisão final (…)."

## E4. Propostas de resolução

<details class="sol" markdown="1"><summary>Solução E1 (X3, V/F): proposta com confiança</summary>

| Pergunta | a | b | c | d | e | Notas |
|---|---|---|---|---|---|---|
| Q1 RF | **V** | F? (discutível) | **V** | V? (discutível) | **F** | (a) [S2]. (c) definição de implícito. (e) os requisitos de utilizador escrevem-se em linguagem natural para facilitar a compreensão [SOL 7.1]. (b) e (d) dependem da interpretação: "para serem mais produtivos" não faz parte da definição (provável F); "obrigatório e comportamental" aproxima-se da noção de RF (provável V). Confiança média |
| Q2 RNF | **F** | **F** | **V** | **V** | **V** | (a) o peso < 2 kg é um RNF em [SOL 7.4]. (b) os RNF não alteram a essência das funcionalidades [S2] |
| Q3 Levantamento | **V** | **V** | **F** | **F** | **V** | Negociação e documentação são atividades próprias. Stakeholders negativos. Combinam-se técnicas. A criatividade ajuda (introspeção, brainstorming) |
| Q4 Arquitetura | **V** | **F** | **F** | **F** (provável) | **F** | (d) a arquitetura é crítica por causa dos atributos de qualidade, do risco e da novidade, e não da complexidade algorítmica dos RF [S7]. Confiança média |
| Q5 Observer | **V** | **F** | **V** (provável) | **F** | **F** | (c) o Observer facilita a extensão quando os observados mudam (novos observadores sem alterar o Subject). Confiança média |
| Q6 Microserviços | **V** (provável) | **F** | **F** | **V** | **F** | {{COMP}}: (a) comunicam por APIs ou mensagens; (b) dados descentralizados; (c) exigem baixo acoplamento; (e) chamadas de rede adicionam latência |
</details>

<details class="sol" markdown="1"><summary>Solução E2.1</summary>

1. **V**: aparência (*look and feel*), usabilidade e normas fazem parte das categorias de Robertson [S2]. Confiança média: "padronização" pode referir-se à categoria legal ou de normas.
2. **F**: a disponibilidade é a fração do tempo em que o sistema está **operacional**.
3. **F**: a usabilidade é facilidade de uso **e de aprendizagem**; a manutenção é outra categoria.
4. **F**: vocabulário **limitado e consistente** [S4].
5. **F**: isso seria uma arquitetura de referência. O modelo de domínio identifica e relaciona os **conceitos** do domínio [S6].
6. **V** [S8].
7. **F**: é probabilidade **×** impacto [S8].
8. **F**: um padrão é independente da linguagem.
9. **V**: um estilo ou padrão arquitetural tem âmbito de sistema [S11].
</details>

<details class="sol" markdown="1"><summary>Solução E3.1 (hotel a–d): proposta</summary>

**(a) User stories**

- F1: Como **cliente**, quero usar o sistema em português, espanhol ou inglês, **para** compreender e concluir a reserva na minha língua.
- F2:
    - Como **cliente** (ou agente de viagens em sua representação), quero criar uma reserva indicando os dados dos hóspedes, a tipologia de quarto e o período, **para** garantir o alojamento.
    - "Alguém" é ambíguo: assumi que é o cliente ou o agente (F0).
- F3: Como **cliente**, quero receber sugestões de serviços adicionais com tarifas especiais quando houver disponibilidade, **para** planear a estadia com vantagem.
- F4: Como **cliente**, quero indicar um cartão de crédito **para** garantir a reserva.
    - A validação do cartão é um requisito de sistema e uma restrição **legal**.
- F5: Como **cliente**, quero contactar o hotel sobre a minha reserva **para** esclarecer ou alterar dados. E, simetricamente, como **rececionista**, quero contactar o cliente.
    - "Por email ou telefone" é uma restrição de canal.

**(b) RNF**

- F1: **usabilidade** e **cultural/política** (internacionalização).
- F2: "**XForms**" é uma **restrição tecnológica** (de solução); os dados pessoais trazem **legal / privacidade (RGPD)** e **segurança**.
- F4: **legal** (mecanismos bancários) e **segurança**.
- F5: **operacional** (canais de interação).
- F6: **manutenção** (modificabilidade).

**(c) Microserviços** {{COMP}}:

- escalabilidade independente por serviço;
- isolamento de falhas (maior disponibilidade);
- implantação independente e heterogeneidade tecnológica.
- Com o custo de mais latência e complexidade operacional, e de dados distribuídos.

**(d) Argumentos para camadas**:

- sistema de dimensão moderada (um hotel), por isso não precisa de escala distribuída;
- menor complexidade operacional e de implantação;
- sem latência de rede entre módulos;
- transações mais simples (reserva + pagamento + disponibilidade).
- A separação em camadas continua a promover a **modificabilidade** [S11].
</details>

<details class="sol" markdown="1"><summary>Solução E3.2 (Observer hotel): proposta</summary>

**Classes**

- `«interface» Subject`: `+registarObservador(o: Observer): void`, `+removerObservador(o: Observer): void`, `+notificarObservadores(): void`.
- `«interface» Observer`: `+atualizar(evento: EventoReserva): void`.
- `DisponibilidadeQuarto implements Subject`:
    - `-tipoQuarto: TipoQuarto`, `-periodo: Periodo`, `-observadores: List<Observer>`, `-estado: Estado`;
    - `+libertar(): void`, que é chamado quando uma reserva não é confirmada e invoca `notificarObservadores()`.
- `ClienteInteressado implements Observer`: `-cliente: Cliente`, `-canal: CanalNotificacao`, `+atualizar(evento)`, que envia a notificação.
- Para F7 (48 h): `Reserva implements Subject` com `+verificarPrazo(agora: DataHora)`. O `Cliente` titular é o observador. Também é válido modelar F7 com um agendador {{INF}}.

**Sequência F8**

1. `Agendador → Reserva: verificarConfirmacao()`. Não está confirmada.
2. `Reserva → DisponibilidadeQuarto: libertar()`.
3. `DisponibilidadeQuarto → DisponibilidadeQuarto: notificarObservadores()`.
4. `loop` por cada observador: `→ ClienteInteressado: atualizar(evento)` → `→ ServicoNotificacao: enviar(cliente, mensagem)`.

**Variante cripto (X1)**

- `Criptomoeda` é o Subject: `-valor`, `+setValor(v)` → notifica.
- `Alerta` / `Investidor` são os Observers: `-limiar: {5, 10, 20}`, `-intervalo: {10 min, 1 h, 4 h}`, `+atualizar(moeda, valor)`, que compara a variação no intervalo e avisa se ultrapassar o limiar.
- Um `ServicoPrecos` externo atualiza o valor.

Propostas minhas; há várias soluções válidas.
</details>

<details class="sol" markdown="1"><summary>Solução E3.3 (reescrita): proposta</summary>

- **R1** → "Como **responsável do agregado**, quero **submeter um pedido de subsídio escolar** para obter o apoio."
    - Justificação: "app que se instala" e "interface adapta-se" são **design** ou RNF. Isso passa a um RNF separado: "A interface deve adaptar-se a ecrãs de dispositivos móveis". "Um dos pais" fica generalizado para "responsável", como diz o enunciado.
- **R3** → "Como **fiscal**, quero **saber diariamente quantos pedidos tenho por processar** para planear o trabalho."
    - "Por email" é **design** (canal).
- **R4** contém **dois requisitos**, por isso divide-se:
    - (R4a) "Como fiscal, quero registar a avaliação de cada pedido que me foi atribuído para fundamentar a decisão";
    - (R4b) "Como responsável camarário, quero registar a decisão final (aceite / rejeitado / dados insuficientes / fora de âmbito) com base nas avaliações, para concluir o processo".
</details>

# F. Revisão rápida

## F1. Definições numa página

| Termo | Definição curta | Fonte |
|---|---|---|
| Requisito | Condição ou capacidade necessária ou exigida (IEEE 610.12); inclui restrições | S2 |
| RF | Funcionalidade para os utilizadores; independente da tecnologia; o conjunto deve ser completo e coerente | S2 |
| RNF | Restrição ou atributo de qualidade; transversal; emergente; crucial para a arquitetura; não muda a essência das funções | S2 |
| Implícito / explícito | Acrescentado pela equipa, não pedido / pedido e documentado | S2 |
| ER: 7 atividades | Iniciação, levantamento, elaboração, negociação, documentação, validação, gestão | S3 |
| User story | Como ‹ator›, quero ‹objetivo› para ‹razão› | S4 |
| Stakeholder negativo | Opõe-se ao sistema, mas deve ser considerado | S5 |
| Modelo de domínio | Conceitos e relações do domínio ("verdades duradouras") | S6 |
| Arquitetura | Organização fundamental: componentes, relações, princípios | S7 |
| Risco | Probabilidade × impacto; esforço proporcional ao risco | S8 |
| Disponibilidade | MTBF/(MTBF+MTTR) | S9 |
| Padrão | Solução comprovada para um problema recorrente num contexto | S10 |
| Strategy / Observer / Decorator | Algoritmos intermutáveis / notificação 1→N / responsabilidades dinâmicas | S10 |
| Princípios OO | Separar o que varia; programar para interfaces; composição > herança; aberto/fechado | S10 |
| Estilo | Componentes + conectores + topologia + restrições | S11 |
| Refatoração | Mudar a estrutura sem mudar o comportamento, em pequenos passos, com testes | S12 |

## F2. Armadilhas de V/F

| Afirmação | Resposta |
|---|---|
| A arquitetura é fortemente condicionada pelos RF | F (pelos atributos de qualidade) |
| Boa arquitetura: baixa coesão / alto acoplamento | F (alta coesão, baixo acoplamento) |
| O RNF modifica muito as funcionalidades | F |
| O RNF afeta só partes do sistema | F (transversal) |
| Os RNF não se influenciam | F (trade-offs) |
| Implícito = documentado pelos engenheiros | F (= não pedido) |
| Levantamento só no início / inclui a negociação | F / F (em sentido estrito) |
| Escrita com sinónimos e vocabulário rico | F |
| Risco = probabilidade / impacto | F (×) |
| O padrão é específico de uma linguagem / é um conjunto de classes | F / F |
| Observer: lista fixa; o Subject é notificado pelos observadores | F / F |
| Observer promove baixa coesão | F (baixo acoplamento) |
| Microserviços: dados centralizados; sem latência | F / F |
| A ER garante todos os requisitos / é exclusiva de software | F / F |

## F3. Lista de verificação antes do exame

- [ ] Escrevo 5 user stories a partir de um texto em 10 minutos, sem design lá dentro.
- [ ] Classifico os RNF por categoria e sei dizer porque é que "XForms" ou "email" são restrições.
- [ ] Desenho o Observer (classes e sequência) para um caso novo em 15 minutos.
- [ ] Sei 3 vantagens e 3 custos dos microserviços e 3 argumentos para camadas.
- [ ] Sei as 7 atividades da ER e onde termina o levantamento.
- [ ] Faço um diagrama de atividades com fork/join e decisões.
- [ ] Confirmei a data do teste (16/12 nos diapositivos vs 18/12 indicado por ti).
