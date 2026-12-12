# A. Orientação

!!! conf "Que disciplina é esta, afinal?"
    A missão fala em "algoritmos e complexidade", mas **todos** os materiais da pasta `DAA/` são de **Dados e Aprendizagem Automática** (Machine Learning, UMinho DI). Isto inclui os diapositivos teóricos (Aula2a–Aula10), as PL 1–10, as fichas 1–10b e as 6 provas de 2021 a 2025.

    Este dossier segue **o conteúdo real das fontes**. Não encontrei nenhum material de "Design e Análise de Algoritmos".

!!! obj "O que este dossier te dá"
    - O **formato estável da prova** (5 grupos, 20 valores), extraído de 6 provas reais.
    - A teoria de cada tema em blocos curtos, com fórmulas e exemplos numéricos dos diapositivos.
    - Um **método para o Grupo 4** (corrigir código sklearn, que vale 6 valores).
    - As perguntas reais de 2023–2025, com propostas de resolução separadas.

## A1. Informação da prova

| Item | Valor | Origem |
|---|---|---|
| Data | **Quarta-feira, 16/12/2026, 09:00–12:00** | Indicada por ti |
| Estrutura (desde 2023) | G1 lacunas (4 v) · G2 desenvolvimento a/b/c (4 v) · G3 4 V/F **justificados** (4 v) · G4 **corrigir código** Python/sklearn (6 v) · G5 escolha V/F, em que **um erro anula um acerto** (2 v) | {{EXP}} nas provas de 14/12/2023, 12/12/2024, 16/01/2025 e 17/12/2025 [X3–X6] |
| Provas anteriores a 2023 | 2021/22 com estrutura diferente (com código Keras); 2022/23 já próxima da atual | {{EXP}} [X1, X2] |
| Peso, nota mínima, consulta | **Não encontrado nas fontes da pasta** | ❓ |

!!! warn "Regra crítica dos grupos 3 e 5"
    - **G3**: "NÃO SÃO CONSIDERADAS respostas para as quais não exista justificação expressa". Um V/F sem justificação vale zero.
    - **G5**: "uma afirmação INCORRETAMENTE assinalada ANULA uma resposta assinalada corretamente". Se não tens a certeza, **deixa em branco**.

## A2. Códigos das fontes

| Código | Ficheiro (pasta `DAA/`) |
|---|---|
| T2a, T2b | `Teoricas/Aula2a - DAA_2627.pdf` (intro, CRISP-DM), `Aula2b` (preparação de dados) |
| T3 | `Teoricas/Aula3 - DAA_2627_RL.pdf` (Regressão **Linear/Logística**; "RL" aqui **não** é reforço) |
| T4, T5, T6 | `Aula4 … DT`, `Aula5 … Ensembles`, `Aula6 … ANN` |
| T8, T9, T10 | `Aula8 … Clustering`, `Aula9 … SVM`, `Aula10 … RL` (Reinforcement Learning) |
| PL1–PL10b | `PPTX PLs/DAA_PL_*.pdf` |
| F1–F10b | `Fichas Praticas/DAA_Ficha_*.pdf` |
| X1 | `Exames de Anos Anteriores/prova escrita 20212022 (final A).pdf` (17/12/2021) |
| X2 | `… 1 frequencia 20222023.pdf` (05/01/2023) |
| X3 | `… 1 frequencia 20232024 (A).pdf` (14/12/2023) |
| X4 | `… Teste_20242025.pdf` (12/12/2024) |
| X5 | `… 2_ExameRecurso_20242025.pdf` (16/01/2025) |
| X6 | `… Teste_A_2526.pdf` (17/12/2025) |

!!! miss "O que não encontrei"
    - **Não há diapositivos da Aula 1 nem da Aula 7.** Pela PL7, a Aula 7 seria interpretabilidade, mas isso é uma inferência.
    - **Não há soluções oficiais** das provas. As resoluções em E são **propostas minhas**, justificadas com os diapositivos.
    - As regras de avaliação (pesos teste/TP, mínimos) não constam dos PDFs analisados.

## A3. Mapa global

<figure>
<svg width="720" height="270" viewBox="0 0 720 270" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial" font-size="12">
<rect x="10" y="10" width="220" height="110" rx="10" fill="#eef4ff" stroke="#1f5fbf" stroke-width="2"/>
<text x="22" y="32" font-weight="bold" fill="#1f5fbf">1 · Processo e dados</text>
<text x="22" y="52">CRISP-DM · SEMMA</text><text x="22" y="70">Limpeza · escala · encoding</text><text x="22" y="88">Binning · feature eng./selection</text><text x="22" y="106">T2a · T2b · PL1/3/5</text>
<rect x="250" y="10" width="220" height="110" rx="10" fill="#ecf8f1" stroke="#1d7a46" stroke-width="2"/>
<text x="262" y="32" font-weight="bold" fill="#1d7a46">2 · Supervisionado</text>
<text x="262" y="52">Regressão linear/logística · GD</text><text x="262" y="70">Árvores · Ensembles</text><text x="262" y="88">RNA · SVM</text><text x="262" y="106">T3–T6, T9 · PL2/4/5/6/8/10a</text>
<rect x="490" y="10" width="220" height="110" rx="10" fill="#fff3ea" stroke="#b5470b" stroke-width="2"/>
<text x="502" y="32" font-weight="bold" fill="#b5470b">3 · Não supervisionado</text>
<text x="502" y="52">K-means · K-medoids</text><text x="502" y="70">Hierárquico · DBSCAN</text><text x="502" y="88">PCA · anomalias · autoencoders</text><text x="502" y="106">T8 · PL9</text>
<rect x="10" y="140" width="340" height="110" rx="10" fill="#f4efff" stroke="#6b3fb5" stroke-width="2"/>
<text x="22" y="162" font-weight="bold" fill="#6b3fb5">4 · Avaliação e afinação (transversal)</text>
<text x="22" y="182">Hold-out · k-fold · LOOCV · estratificação</text><text x="22" y="200">Matriz de confusão · precision/recall/F1 · MAE/MSE/RMSE</text><text x="22" y="218">Hiperparâmetros · GridSearch/RandomSearch · overfitting</text><text x="22" y="236">PL2 · PL5 · PL6 · PL7 (interpretabilidade)</text>
<rect x="370" y="140" width="340" height="110" rx="10" fill="#fff9e0" stroke="#8a6d00" stroke-width="2"/>
<text x="382" y="162" font-weight="bold" fill="#8a6d00">5 · Aprendizagem por reforço</text>
<text x="382" y="182">Agente · estado · ação · recompensa · política</text><text x="382" y="200">V(s), Q(s,a) · γ · exploração vs exploração (ε-greedy)</text><text x="382" y="218">Q-learning (off-policy) vs SARSA (on-policy)</text><text x="382" y="236">T10 · PL10b · F10b</text>
</svg>
<figcaption>Os cinco blocos da matéria, segundo os diapositivos teóricos e as PL.</figcaption>
</figure>

| Bloco | Prioridade | Porquê (ver D) |
|---|---|---|
| Código sklearn/pandas (G4) | {{E}} | 6 v em **todas** as provas desde 2022/23 |
| Ensembles (bagging, boosting, RF, XGBoost, voting) | {{E}} | Presente em X2–X6 |
| Preparação de dados (escala, encoding, binning, limpeza, FE) | {{E}} | Presente em X2, X3, X4, X5, X6 |
| Métricas e validação | {{E}} | Presente em praticamente todas |
| Reforço (Q-learning vs SARSA, off/on-policy, função valor) | {{E}} | X2, X5 e o G2 inteiro de X6 |
| SVM (margem, kernel, classificação e regressão) | {{E}} | X3, X4, X6 |
| Clustering (K-means, DBSCAN, elbow, hierárquico) | {{I}} | X2, X3, X5, X6 |
| Regressão linear/logística, GD, Lasso | {{I}} | X2, X5, X6 |
| Hiperparâmetros e tuning | {{I}} | X3 (G2 inteiro), X4, X5 |
| RNA (softmax, camadas, ativação) | {{I}} | X1, X5 |
| Interpretabilidade (SHAP, permutation, MDI) | {{C}} | Só nas PL7 e F7; nunca apareceu nas provas |
| Áudio (librosa, STFT) da PL10a | {{C}} | Contexto da ficha; não é matéria de prova |

## A4. Como estudar hoje (16:50–18:00)

| Hora | Tarefa | Saída concreta |
|---|---|---|
| 16:50–17:00 | Ler A1, D1 e D2 (formato e frequências) | Saber o que vale pontos |
| 17:00–17:25 | Fazer E1 (G4 de 2025/26) **sem ajuda**, depois corrigir com C2 | Lista dos teus erros de API |
| 17:25–17:45 | Fazer os V/F de E2 (G3 e G5 de 2025/26 e 2024/25) | Taxa de acerto |
| 17:45–18:00 | Rever F1 (fórmulas) e anotar os 5 conceitos mais fracos | Plano para amanhã |

# B. Explicação por tema

!!! obj "Objetivos da parte B"
    Definir cada conceito numa frase, conhecer o "porquê" (vantagens e limites) e ligar cada um ao código sklearn correspondente.

## B1. Fundamentos e processo {{E}}

- **ML vs Data Science** [T2a]: o ML é o conjunto de algoritmos que aprendem padrões a partir de dados; a DS é o processo completo, da pergunta à decisão.
- **Paradigmas** [T2a, p. 12–14]:
    - **supervisionado**: há rótulo; classificação (rótulo discreto) ou regressão (contínuo);
    - **não supervisionado**: sem rótulo; clustering, redução de dimensionalidade, anomalias;
    - **por reforço**: um agente aprende por recompensas.
- **Simbólico vs não simbólico** [T2a]: modelos interpretáveis (árvores, regras) vs "caixas-pretas" (RNA, SVM com kernel).

!!! def "CRISP-DM [T2a, p. 16, 18]"
    Tem 6 fases, iterativas:

    1. **Business understanding**
    2. **Data understanding**
    3. **Data preparation**
    4. **Modeling**
    5. **Evaluation**
    6. **Deployment**

    A preparação de dados vem **antes** da modelação e é a fase mais demorada, porque os dados reais são **incompletos, ruidosos e inconsistentes**. Isto é a lacuna de X2, G1 Q1.

!!! def "SEMMA [T2a, p. 17]"
    **Sample, Explore, Modify, Model, Assess**: metodologia da SAS, centrada na parte técnica (sem fase de negócio nem de deployment).

## B2. Preparação e exploração de dados {{E}}

### B2.1 Qualidade dos dados [T2b, p. 2–6]

- **Problemas**: valores em falta, duplicados, ruído, **outliers** e inconsistências.
- **Exemplo de enviesamento** (Wald, aviões da 2.ª Guerra) [T2b, p. 3]: só se observavam os aviões que voltavam. É o chamado **viés de sobrevivência**.
- **Limpeza** (lacuna de X5, G1 Q1): tratar **valores em falta**, **remover duplicados**, **corrigir ruído e inconsistências** e tratar **outliers**.

### B2.2 Escalonamento (feature scaling) [T2b, p. 18–19] {{E}}

| | Normalização (min–max) | Standardização (z-score) |
|---|---|---|
| Fórmula | x' = (x − min)/(max − min) | z = (x − μ)/σ |
| Resultado | Intervalo **[0, 1]** | **Média 0, desvio padrão 1** |
| Quando | Distribuição desconhecida ou não gaussiana; algoritmos baseados em distâncias e RNA | Dados **aproximadamente gaussianos**; sensível a outliers em menor grau |
| sklearn | `MinMaxScaler` | `StandardScaler` |

!!! warn "Armadilha (X6 G5 Q2)"
    "A **normalização** é mais apropriada quando os dados seguem uma distribuição gaussiana" é **falso**: para isso usa-se a **standardização**. As lacunas de X6 G1 Q1 são **normalização** e **standardização**.

### B2.3 Outliers [T2b, p. 19]

- **Deteção**:
    - **estatística**: IQR (boxplot: abaixo de Q1 − 1,5·IQR ou acima de Q3 + 1,5·IQR) ou z-score;
    - **por conhecimento do domínio**;
    - **por modelo**: Isolation Forest, LOF [T8, p. 13].
- **Tratamento**: remover (*drop*) ou limitar (*capping*), com cuidado para não perder informação legítima.

### B2.4 Valores em falta [T2b, p. 23]

- Remover linhas ou colunas, ou **imputar** (média, mediana, moda, ou com modelo).
- No pandas: `isna()`, `dropna()`, `fillna()`.

### B2.5 Variáveis categóricas (encoding) [T2b, p. 24; PL5] {{E}}

| Técnica | Como funciona | Cuidado |
|---|---|---|
| **Label encoding** | Cada categoria passa a um inteiro | Introduz uma **ordem artificial**. Só é adequado para ordinais ou para árvores |
| **One-hot encoding** | Uma coluna binária por categoria | **Não** preserva ordem. Muitas categorias dão muitas colunas |
| **Binary encoding** | O inteiro em bits, distribuído por colunas | Compacto |
| `replace`, `factorize`, backward difference | Variantes vistas na PL5 | — |

!!! warn "Armadilha (X6 G5 Q2)"
    "O one-hot transforma cada categoria num **inteiro único, preservando a ordem**" é **falso**: isso descreve o *label encoding*, e o one-hot não preserva a ordem.

!!! warn "Variável categórica (X2 G5)"
    Uma variável categórica **não pode ser usada como número ou quantidade**. Pode ser codificada com números e **pode** ser o alvo (é o caso da classificação).

### B2.6 Binning (discretização) [T2b, p. 25; PL3; F3] {{I}}

- Agrupa valores **contínuos** em intervalos. Há duas variantes:
    - **largura igual** (*equal width*, `strategy='uniform'`);
    - **frequência igual** (*equal frequency*, `strategy='quantile'`).
- Reduz o ruído e o número de valores distintos, mas **perde informação**. Por isso "o binning adiciona informação" é **falso** (X6 G5 Q2).
- sklearn: `KBinsDiscretizer(n_bins, encode='ordinal', strategy=...)`. Os limites dos intervalos ficam em **`bin_edges_`** (com letras minúsculas; em X3 e X5 o código usa `bin_Edges_`, que está errado).

### B2.7 Feature engineering e feature selection [T2b, p. 20–22, 25–28] {{E}}

!!! def "Feature engineering"
    Criar ou transformar atributos a partir dos dados disponíveis, para dar ao modelo representações **mais informativas** e melhorar as previsões. Exemplos:

    - extrair dia da semana, mês ou hora de uma data;
    - criar rácios e interações;
    - binning;
    - encoding;
    - agregações.

    Isto é a lacuna de X2 G1 Q3 e o G2 de X4.

!!! def "Feature selection"
    Escolher um subconjunto de atributos **relevantes**, removendo os redundantes ou irrelevantes. Reduz a dimensionalidade, o overfitting e o custo, e pode melhorar a exatidão (X6 G5 Q2: **V**). Há três famílias:

    - **filtro**: variância, correlação, χ²;
    - **wrapper**: SFS e SBS (seleção sequencial para a frente e para trás);
    - **embedded**: Lasso (L1), importância em árvores.

    A **PCA** (projeção) é redução de dimensionalidade por **extração**, e não por seleção [T2b, p. 22].

### B2.8 Estatística descritiva [PL1; PL3]

- **Média, mediana, moda.**
- **Variância** σ² = Σ(x − μ)²/n e desvio padrão σ.
    - Exemplo do PL1 com (1, 4, 5, 4, 8): μ = 4,4; σ² = **5,04**; σ ≈ **2,24**.
- **Percentis**, **IQR = Q3 − Q1**, **covariância** e **correlação** (entre −1 e 1).
- **Assimetria** (`skew()`): > 0 tem a cauda à direita.
- **Curtose** (`kurt()`): no pandas é a curtose em **excesso** (a da normal é 0) {{COMP}}.

## B3. Avaliação de modelos {{E}}

### B3.1 Validação [PL2, p. 41–48; T3]

- **Hold-out**: divide os dados em **treino** e **teste** (ex.: 70/30). É uma técnica de **partição** de dados (lacuna de X3 G1 Q1). sklearn: `train_test_split(X, y, test_size=0.3, random_state=…)`.
- **k-fold cross-validation**: divide em **k** partes; treina k vezes, de cada vez com uma parte como teste, e faz a média (lacuna de X4 G1 Q2). Valor típico k = 10 [PL2].
- **LOOCV**: k = n.
- **Estratificação**: `StratifiedKFold` e `StratifiedShuffleSplit` mantêm a proporção das classes em cada partição.
- **Treino / validação / teste**: na PL8, 70/10/20.

### B3.2 Matriz de confusão e métricas de classificação [PL2, p. 18–21] {{E}}

| | Previsto + | Previsto − |
|---|---|---|
| **Real +** | VP (TP) | FN |
| **Real −** | FP | VN (TN) |

| Métrica | Fórmula | Pergunta a que responde |
|---|---|---|
| Accuracy | (VP+VN)/total | Que fração acertei? |
| **Precision** | VP/(VP+FP) | Dos que **previ** positivos, quantos o são? |
| **Recall** (sensibilidade) | VP/(VP+FN) | Dos **realmente** positivos, quantos apanhei? |
| Especificidade | VN/(VN+FP) | Dos negativos, quantos acertei? |
| F1 | 2·P·R/(P+R) | Equilíbrio entre P e R |

!!! conf "Erro nos diapositivos PL2 [PL2, p. 21]"
    O diapositivo associa **precision → "Sensitivity"** e **recall → "Specificity"**. Isso **contradiz** a definição padrão: **recall = sensibilidade**, e **especificidade = VN/(VN+FP)**. Usa a definição padrão, que é coerente com X6 G1 Q4 (precision = VP / previstos positivos; recall = VP / realmente positivos).

!!! ex "Exatidão a partir da matriz (X1, G4)"
    Matriz [[50, 10], [5, 100]], n = 165. Acertos = 50 + 100 = 150, logo **accuracy = 150/165 ≈ 0,909**. A afirmação da prova com "165/150" é falsa: o valor estaria invertido e seria maior do que 1.

!!! warn "A matriz de confusão não é métrica de RL (X2 G3 Q3)"
    É uma ferramenta de avaliação de **classificação supervisionada**. Em reforço avalia-se a **recompensa acumulada** ou o retorno. A afirmação é **F**.

### B3.3 Métricas de regressão [PL2, p. 33–38]

- **MAE** = média de |erro|.
- **MSE** = média de erro².
- **RMSE** = √MSE, nas mesmas unidades que y.
- Exemplo PL2:
    - erros (1, −1, 3, 3): MAE 2, MSE 5, RMSE 2,24;
    - erros (0, 0, 0, 10): MAE 2,5, MSE 25, RMSE 5.
    - Moral: **MSE e RMSE penalizam muito os erros grandes**.
- Também R² (coeficiente de determinação) {{COMP}}.

!!! warn "Métrica errada para o problema (padrão do G4)"
    `mean_absolute_error` e `MSE` aplicados a um **classificador** são erros que o G4 costuma incluir (X2, X4). Para classificação usa-se accuracy, a matriz de confusão e o `classification_report`.

### B3.4 Overfitting, underfitting e curvas [T3; T6, p. 25–31]

- **Overfitting**: o modelo decora o treino, com erro de treino baixo e de teste alto (variância alta).
- **Underfitting**: o modelo é demasiado simples, com os dois erros altos (viés alto).
- **Diagnóstico por curvas de aprendizagem**:
    - um fosso grande entre treino e validação indica overfitting;
    - as duas curvas altas e juntas indicam underfitting.
- **Remédios para overfitting**:
    - mais dados;
    - regularização;
    - poda (árvores);
    - dropout e early stopping (RNA);
    - ensembles (bagging).

## B4. Regressão linear e logística, descida do gradiente [T3] {{I}}

!!! def "Regressão linear [T3]"
    - Prevê um **valor contínuo** (variável **dependente**) a partir de variáveis **independentes**, com h(x) = θ₀ + Σθⱼxⱼ. Estas são as lacunas de X5 G1 Q2.
    - **Custo**: J(θ) = (1/2m)·Σ(h(xᵢ) − yᵢ)².
    - **Solução fechada** (equação normal): θ = (XᵀX)⁻¹Xᵀy.

!!! def "Descida do gradiente [T3, p. 15–19]"
    - Atualização: **θⱼ := θⱼ − α·(1/m)·Σ(h(xᵢ) − yᵢ)·xⱼ⁽ⁱ⁾**.
    - O gradiente aponta para onde o custo **cresce** mais depressa, por isso dá-se um passo na **direção oposta**. É o que diz X6 G3 Q3, que é **V**.
    - **Taxa de aprendizagem α**: se for pequena, converge **lentamente**; se for grande, **oscila ou diverge**.
    - Variantes: **batch** (todos os exemplos), **estocástica** (1 exemplo), **mini-batch**.

!!! key "Porque é que a GD converge mal (X2 G2)"
    - α mal escolhido: demasiado alto diverge, demasiado baixo é lento.
    - Atributos **sem escalonamento** (curvas de nível alongadas).
    - Função **não convexa**, com mínimos locais ou planaltos (RNA).
    - Poucas iterações ou gradientes que desaparecem ou explodem.
    - **Exemplos de algoritmos que usam GD**: regressão linear e logística, RNA (*backpropagation*), **Gradient Boosting / XGBoost** (descida do gradiente no espaço das funções, T5) e SVM linear (SGD).

!!! def "Regressão logística [T3, p. 9–10, 20]"
    - É **classificação**, apesar do nome. Usa a **sigmoide** σ(z) = 1/(1 + e⁻ᶻ), que dá uma **probabilidade**; o limiar é 0,5.
    - O custo é o **log-loss**: penaliza muito uma previsão confiante e errada.
    - Para multiclasse usa **one-vs-rest**.
    - Solvers na PL4 e na F4: `liblinear` (l1/l2), `lbfgs`, `saga` (elasticnet).

!!! warn "Armadilhas (X6 G3 Q4; X4 G3 Q2)"
    - "Para prever a **sobrevivência** (sim/não) o modelo mais adequado é a regressão **linear**, por a variável-alvo ser contínua" é **F**: o alvo é **binário**, por isso usa-se classificação (regressão logística).
    - "A regressão logística prevê a probabilidade de uma classe e é usada em classificação binária" é **V**.

!!! def "Regularização [T3, p. 21; PL4]"
    - Junta ao custo uma penalização dos coeficientes, para reduzir o overfitting.
    - **Lasso (L1)**: λΣ|θⱼ|. Pode pôr coeficientes **exatamente a 0**, o que faz **seleção de atributos**.
    - **Ridge (L2)**: λΣθⱼ². **Encolhe** os coeficientes, mas não os anula.
    - **Elastic net**: combina as duas.
    - X6 G3 Q2: com 100 colunas das quais só 5 importam, o Lasso é o mais adequado, por eliminar as irrelevantes. **V**.

## B5. Árvores de decisão [T4; PL2; PL5; F2; F5] {{E}}

- **Estrutura**:
    - os nós internos fazem um teste a um atributo;
    - os ramos são os resultados do teste;
    - as folhas dão a classe (classificação) ou um valor (regressão, que minimiza o **SSR**).
- **Servem para classificação E regressão** (X4 G5: V, F, V, F).
- **Gini** = 1 − Σpₖ². É a impureza de um nó, e escolhe-se a divisão com o **menor Gini ponderado** [T4, p. 5–8].

!!! ex "Gini do diapositivo [T4, p. 5]"
    - Nó com 105 / 39: 1 − (105/144)² − (39/144)² = **0,395**.
    - O outro nó dá 0,336. O Gini ponderado é **0,364**.
    - Comparando os atributos: ChestPain 0,364; BloodCirc **0,360**; Blocked 0,381. Escolhe-se o menor, **BloodCirc**.
    - Para **atributos contínuos**: ordenar, testar os **pontos médios** entre valores consecutivos e escolher o de menor Gini.

- **Algoritmos** [T4, p. 18]: ID3 (entropia), C4.5/J48, **CART** (Gini, binária; é a base do sklearn) e CHAID.
- **Poda (pruning)**:
    - **pré-poda** (parar cedo): `max_depth`, `min_samples_split`, `min_samples_leaf`;
    - **pós-poda** (cost-complexity): Rα(T) = R(T) + α·|T|, que no sklearn é `ccp_alpha` [T4, p. 17; PL5; F5].
- **Vantagens**:
    - interpretáveis;
    - pouca preparação de dados (não precisam de escalonamento);
    - lidam com dados categóricos **em teoria**.
- **Desvantagens**:
    - **overfitting** fácil;
    - instáveis (pequenas mudanças nos dados dão uma árvore diferente).

!!! conf "Pré- ou pós-poda? [T4, p. 17] vs [PL5; F5]"
    A Aula 4 lista `max_depth` em "Post-pruning", enquanto a PL5 e a Ficha 5 tratam `max_depth` como **pré-poda** e `ccp_alpha` como **pós-poda**. A classificação habitual é a da PL5 e da F5: `max_depth` limita o crescimento **durante** a construção. Num exame, **explica o critério** que estás a usar.

!!! warn "Armadilhas"
    - "As árvores são incapazes de lidar com dados categóricos" (X5 G3 Q4) é **F**: conceptualmente dividem por categorias (ID3, C4.5). Nota: a implementação do sklearn exige codificação numérica {{COMP}}. Menciona isto na justificação.
    - "Uma árvore costuma ter melhor desempenho que uma Random Forest e mitiga o overfitting" (X2 G3 Q1) é **F**: o RF, por bagging, **reduz** o overfitting de uma árvore única.
    - "As árvores são menos propensas a overfitting do que as RNA" (X3 G3 Q3) é **F**, ou pelo menos discutível. As árvores **sem poda** são muito propensas a overfitting, e o diapositivo lista-o como fraqueza [T4]. Justifica com a poda e a profundidade.

## B6. Ensembles [T5; PL6; F6] {{E}}

| Técnica | Ideia | Treino | Reduz sobretudo |
|---|---|---|---|
| **Max voting** (hard) | Cada modelo vota numa classe e ganha a mais votada | Paralelo | — |
| **Soft voting / averaging** | Média das probabilidades (ou das previsões, em regressão) | Paralelo | — |
| **Weighted average** | Média com pesos por modelo | Paralelo | — |
| **Bagging** | Modelos iguais em **amostras bootstrap** e agregação por voto ou média | **Paralelo, independente** | **Variância** |
| **Random Forest** | Bagging de árvores com **subconjunto aleatório de atributos** em cada divisão (√n em classificação) | Paralelo | Variância |
| **Boosting** (AdaBoost, Gradient Boosting, XGBoost) | Modelos **sequenciais**: cada um corrige os erros dos anteriores | **Sequencial** | **Viés** (e variância) |
| **Stacking** | Um **meta-modelo** aprende a combinar as previsões dos modelos base | Duas camadas | — |
| **Blending** | Como o stacking, mas com um conjunto de validação *hold-out* | Duas camadas | — |

!!! ex "Hard vs soft voting [T5, p. 4]"
    - Três modelos dão P(A) = 99 %, 49 % e 49 %.
    - **Hard voting**: votos A, B, B, logo **B**.
    - **Soft voting**: média de P(A) = 65,67 %, logo **A**.
    - Moral: os dois métodos podem discordar.

- **OOB (out-of-bag)** [T5, p. 7]: cada amostra bootstrap deixa de fora cerca de **1/3** dos exemplos, que servem para estimar o erro **sem** um conjunto de validação separado.
- **XGBoost** [T5, p. 9–10]:
    - gradient boosting otimizado: usa **descida do gradiente** para minimizar a perda ao acrescentar árvores (lacuna de X4 G1 Q3: "Gradient Boosting / XGBoost … gradiente … estimadores/árvores");
    - **regularização**, paralelização e tratamento de valores em falta.
- **Heterogeneidade** [T5] (lacuna de X5 G1 Q3): combinar modelos **semelhantes** pouco acrescenta; combinar **algoritmos diferentes** (heterogéneos) melhora a generalização.

!!! key "Bagging vs boosting (X3 G3 Q4; X5 G2)"
    - "O bagging e o boosting seguem o mesmo princípio subjacente" é **F**.
    - **Bagging**: modelos **independentes** em paralelo, cada um treinado numa amostra bootstrap, com voto ou média. Reduz a **variância**.
    - **Boosting**: modelos **sequenciais**, que dão mais peso aos erros anteriores. Reduz o **viés**.
    - **Exemplos de aplicação**: deteção de fraude, diagnóstico médico, competições Kaggle (X5 G2 c) {{COMP}}.

!!! warn "Boosting (X2 G5): marcar só o certo"
    O significado de boosting é **"treinar modelos iterativamente de acordo com os erros de classificação"**.

    - "Fazer modelos votar" descreve voting ou bagging.
    - "Dividir aleatoriamente os dados" descreve bagging.

**API sklearn** [PL6]:

- `RandomForestClassifier(n_estimators=…)`;
- `BaggingClassifier(estimator=DecisionTreeClassifier(), n_estimators=…, bootstrap=True)`;
- `GradientBoostingClassifier`, `xgboost.XGBClassifier`;
- `VotingClassifier(estimators=[('lr', m1), …], voting='hard'|'soft')`;
- `StackingClassifier(estimators=[…], final_estimator=…)`.

## B7. Redes neuronais artificiais [T6; PL8; F8] {{I}}

- **Neurónio**: soma ponderada das entradas mais o **bias**, seguida de uma **função de ativação**:
    - sigmoide;
    - tanh;
    - **ReLU** = max(0, x);
    - linear;
    - gaussiana [T6, p. 9].
- **Exemplo AND** [T6]: pesos −30 (bias), 20 e 20 com sigmoide. Só (1,1) dá z = 10, logo σ ≈ 1.
- **XNOR** = (x₁ AND x₂) OR (NOT x₁ AND NOT x₂). Exige uma **camada escondida** [T6, p. 16].
- **Camadas e fronteiras** [T6]:
    - 1 camada: região linear;
    - 2 camadas: regiões convexas;
    - 3 camadas: regiões arbitrárias.
- **Heurística** [T6]: número de nós escondidos entre metade e o dobro do número de entradas.
- **Saídas multiclasse**: one-hot e **softmax**, que dá uma distribuição de probabilidade sobre **K > 2 classes** [T6, p. 17].
    - X5 G3 Q1, "o softmax é usado para classificação **binária**", é **F**: o softmax é para **multiclasse**, e no caso binário usa-se a sigmoide.
- **Treino**:
    - **backpropagation** do erro, com descida do gradiente;
    - hiperparâmetros: learning rate, **épocas** e **batch size** [T6, p. 18–21].
- **Regularização**: **dropout**, batch normalization, data augmentation, early stopping [T6, p. 27–31].
- **PyTorch** [PL8; F8]:
    - camadas `nn.Linear`, `nn.ReLU`;
    - perda `CrossEntropyLoss` (que já inclui o softmax);
    - otimizadores `SGD` ou `Adam`;
    - inicialização Xavier ou Kaiming;
    - split 70/10/20 e normalização.

!!! warn "Escolha múltipla de RNA (X5 G5 Q2)"
    | Afirmação | Resposta |
    |---|---|
    | "Só podem ter duas camadas" | F |
    | "A função de ativação é escolhida consoante o problema" | V |
    | "Aplicam-se a imagens e vídeos" | V |
    | "Requerem grandes volumes de dados para serem eficazes" | V em geral, como fraqueza listada [T6] |

    A última é discutível; se tiveres dúvida, deixa em branco (um erro anula um acerto).

## B8. Aprendizagem não supervisionada [T8; PL9; F9] {{I}}

### B8.1 Clustering

| Algoritmo | Ideia | Precisa de k? | Notas |
|---|---|---|---|
| **K-means** | Atribui cada ponto ao **centróide** (média) mais próximo e recalcula até estabilizar | **Sim** | Clusters esféricos; sensível à inicialização e aos outliers; exige escala |
| **K-medoids (PAM)** | Usa **medóides**, que são **pontos reais** do dataset | Sim | Mais robusto a outliers [PL9] |
| **K-modes** | Para dados categóricos | Sim | — |
| **Hierárquico** | Aglomerativo, construindo um **dendrograma**; o *linkage* pode ser single, complete, average, centroid ou **Ward** | **Não** (corta-se o dendrograma) | [T8, p. 21–22] |
| **DBSCAN** | Densidade: `eps` e `min_samples`; pontos core, border e ruído | **Não** | Encontra formas arbitrárias e **marca anomalias** (ruído) [T8, p. 26–28] |
| Outros | Spectral, affinity propagation, mean shift, BIRCH | — | [T8] |

- **Escolher k**:
    - **método do cotovelo** (elbow): o ponto onde a redução da inércia **deixa de ser significativa** [T8, p. 18];
    - **silhouette**;
    - heurística inicial k ≈ √n [T8].
- **Avaliação com rótulos conhecidos** [PL9]: homogeneity, completeness, V-measure, ARI, AMI. Sem rótulos usa-se a **silhouette**.
- **eps do DBSCAN**: lê-se no "cotovelo" do gráfico das k-distâncias [PL9].

!!! warn "Escolha múltipla de clustering (X6 G5 Q1)"
    | Afirmação | Resposta |
    |---|---|
    | O DBSCAN não exige k e permite detetar anomalias | V |
    | O K-means usa medóides | F (usa centróides) |
    | No elbow, k é *sempre* onde a redução é máxima | F |
    | O hierárquico exige k | F |

    Relacionadas:

    - "Em **todos** os algoritmos de clustering é preciso justificar o número de clusters" (X2 G3 Q4) é **F**: o DBSCAN e o hierárquico não o exigem à partida.
    - "É possível usar não supervisionado mesmo com rótulos" (X3 G3 Q1) é **V**: os rótulos são simplesmente ignorados, ou usados para **avaliar** os clusters.

### B8.2 Redução de dimensionalidade e anomalias [T8, p. 6–13]

- **PCA**, em 5 passos:
    1. standardizar;
    2. calcular a matriz de covariância;
    3. obter os vetores e valores próprios;
    4. ordenar e escolher os componentes;
    5. projetar.
- Outras técnicas: LLE, Isomap, **t-SNE** (visualização) e **autoencoders** (redes que comprimem e reconstroem; F9, PL9).
- **Anomalias**: IQR, **Isolation Forest**, One-class SVM, LOF, MCD.

## B9. SVM [T9; PL10a; F10a] {{E}}

!!! def "Ideia central [T9, p. 11–18]"
    Encontrar o **hiperplano** que separa as classes com a **margem máxima**, isto é, a maior distância aos pontos mais próximos, que são os **vetores de suporte**. X6 G3 Q1 é **V**.

    - **Margem dura**: separação perfeita.
    - **Margem suave**: aceita erros, com a perda **hinge** = max(0, 1 − y·f(x)).
    - **C** (regularização):
        - C **baixo** dá uma **margem maior** e tolera mais erros;
        - C alto aproxima-se da margem dura e arrisca overfitting.

- **Truque do kernel** [T9, p. 19–26]: quando os dados não são linearmente separáveis, um **kernel** projeta-os implicitamente num espaço de **dimensão superior**, onde existe um **hiperplano** separador (lacunas de X6 G1 Q3). Kernels:
    - linear;
    - polinomial;
    - **RBF** = exp(−γ‖x − x'‖²), com **γ** a controlar o alcance de cada ponto (γ alto dá uma fronteira mais "enrugada");
    - sigmoide.
- **Multiclasse** [T9, p. 28]:
    - **OvR** (one-vs-rest);
    - **OvO**, que treina n(n−1)/2 classificadores.
    - O diapositivo indica OvR como predefinição. No sklearn o `SVC` treina internamente OvO (`decision_function_shape='ovr'` só muda a forma da saída) {{COMP}}.
- **SVR**: a versão para **regressão** [T9, p. 30–31]. As SVM são um algoritmo **supervisionado** para **classificação e regressão** (lacunas de X3 G1 Q2).
- **Desequilíbrio de classes**: `class_weight='balanced'` ou oversampling. Por isso "não lidam com dados desbalanceados mesmo com pesos" (X4 G5 Q2) é **F**.

## B10. Aprendizagem por reforço [T10; PL10b; F10b] {{E}}

- **Termos** [T10]:
    - **agente**, **ambiente**, **estado** s, **ação** a, **recompensa** r;
    - **política** π (o que fazer em cada estado);
    - **episódio**.
- **Retorno descontado**: G = Σ γⁱ·rᵢ, com 0 ≤ γ ≤ 1. Um γ próximo de 1 valoriza o futuro.
- **Função valor** (X6 G2 Q1):
    - **V(s)** é o retorno **esperado** a partir de s, seguindo a política π;
    - **Q(s,a)** é o retorno esperado ao fazer a em s e depois seguir π.
    - Medem quão "bom" é um estado (ou um par estado-ação) **a longo prazo**, e não só pela recompensa imediata.
- **Model-free vs model-based**: o Q-learning e o SARSA são **model-free**.
- **Exploração vs aproveitamento (exploitation)**: com **ε-greedy**, com probabilidade ε escolhe-se uma ação aleatória e caso contrário a melhor conhecida [T10, p. 8–10].

!!! def "Q-learning vs SARSA [T10, p. 9–18]"
    - **Q-learning (off-policy)**: Q(s,a) ← Q(s,a) + α·[r + γ·**maxₐ' Q(s',a')** − Q(s,a)]. Atualiza com a **melhor ação futura**, independentemente da ação que a política de comportamento (ε-greedy) vai de facto tomar. Assim aprende a política ótima (greedy) enquanto explora.
    - **SARSA (on-policy)**: Q(s,a) ← Q(s,a) + α·[r + γ·**Q(s',a')** − Q(s,a)], em que a' é a ação **efetivamente escolhida** pela política atual. O nome vem de (S, A, R, S', A'). É mais "prudente" durante a exploração.
    - As lacunas de X5 G1 Q4 são **Q-learning, off-policy, SARSA, on-policy**.

!!! warn "Off-policy (X2 G3 Q2)"
    "O off-policy avalia e otimiza **a mesma** política usada para escolher as ações" é **F**: isso é **on-policy**. O off-policy aprende uma política (alvo, greedy) diferente da que gera o comportamento.

!!! ex "Exemplo das salas [T10, p. 13–15]"
    - Versão simplificada sem α: Q(s,a) = R(s,a) + γ·max Q(s',a'), com γ = 0,8.
    - Q(3,1) = 0 + 0,8·max(Q(1,3), Q(1,5)) = 0 + 0,8·max(0, 100) = **80**.
    - Depois de convergir, normaliza-se (÷500) e segue-se o maior Q. A partir da sala 2, o caminho é 2 → 3 → 1 → 5.

!!! conf "Inconsistências nos diapositivos de RL"
    - **[T10, p. 13]**: a fórmula aparece com "Alfa" num diapositivo e com "Gamma" noutro. A versão simplificada **não tem taxa de aprendizagem α**: é a equação com γ (desconto). Na fórmula geral existem **α (aprendizagem)** e **γ (desconto)**, com papéis diferentes.
    - **[PL10b, p. 15]**: "If rate = 1, nothing is added to current Q-value" está **incorreto** para α. Com α = 1 o valor antigo é **totalmente substituído** pelo alvo r + γ·max Q; é com **α = 0** que nada muda. Esta correção é {{COMP}} e resulta diretamente da fórmula.

- **Aplicação do Q-learning** (X6 G2 Q3): robótica e navegação (o agente aprende rotas por tentativa e erro), jogos, controlo de semáforos, gestão de energia. Justifica sempre: estados e ações discretos (ou discretizáveis), recompensa definível e sem modelo do ambiente {{COMP}}.
- **PL10b / F10b**: CartPole-v1 (Gymnasium).
    - Ações: esquerda e direita.
    - Recompensa: +1 por passo.
    - Termina se o ângulo passar de ±12°, a posição de ±2,4, ou ao fim de 500 passos.
    - Estado contínuo **discretizado** em 50 bins para usar uma tabela Q.

## B11. Interpretabilidade [PL7; F7] {{C}}

- **Global vs local**: explica o modelo inteiro ou uma previsão concreta.
- **Model-agnostic vs model-specific.**
- **MDI** (*mean decrease in impurity*): é o `feature_importances_` das árvores e do RF. Tem viés a favor de atributos com muitos valores.
- **Permutation importance**: baralha uma coluna e mede a perda de desempenho. É agnóstica ao modelo.
- **SHAP**: contributos por atributo, baseados nos valores de Shapley, locais e agregáveis.
- **PDP**: efeito médio de um atributo na previsão.

## B12. Hiperparâmetros e tuning [PL5; F5; T6] {{I}}

!!! def "Parâmetro vs hiperparâmetro [PL5]"
    - **Parâmetros** são **aprendidos** a partir dos dados: pesos da regressão ou da RNA, divisões de uma árvore.
    - **Hiperparâmetros** são **definidos antes** do treino e controlam o processo: `max_depth`, `n_estimators`, `C`, `gamma`, learning rate, k.
    - X5 G3 Q3 é **V**.

- **Tuning** (X3 G2):
    - **GridSearchCV** testa **todas** as combinações de uma grelha, com validação cruzada;
    - **RandomizedSearchCV** testa amostras aleatórias, o que é mais barato em espaços grandes;
    - Bayesian optimization {{COMP}}.
    - Com `refit=True` (predefinição), o `GridSearchCV` treina no fim o melhor modelo, disponível em **`best_estimator_`**. Também existem `best_params_` e `best_score_`.
- "O tuning faz-se só uma vez" (X4 G3 Q4) é **F**: é iterativo e repete-se quando os dados ou o modelo mudam.

# C. Fichas práticas e metodologia

!!! obj "Objetivos"
    Saber que ficha treina que teoria, e ter um **método fiável para o Grupo 4**.

## C1. Fichas e teoria

| Ficha | Conteúdo | Teoria |
|---|---|---|
| F1 | Instalação do ambiente (conda/venv) | — |
| F2 | Churn: árvore de decisão, **10-fold CV**, `f1_macro`, matriz de confusão, `criterion` e `max_depth` | B3, B5 |
| F3 | Exploração: sentimentos (`age_binned` por **frequência igual**, `groupby`, moda); dataset EPL | B2.6, B2.8 |
| F4 | Regressão linear (Ecommerce: MAE, MSE, RMSE) e logística (Advertising: 3 solvers) | B3.3, B4 |
| F5 | Feature engineering, poda de árvores (`max_depth` pré-poda, `ccp_alpha` pós-poda), **GridSearchCV** no Titanic | B2.7, B5, B12 |
| F6 | Ensembles: max voting, bagging, boosting, stacking; regressão de `Fare` | B6 |
| F7 | Interpretabilidade: importância no RF, MDI, permutation, SHAP, XGBoost | B11 |
| F8 | RNA MLP em PyTorch | B7 |
| F9 | Clustering (K-means, K-medoids, DBSCAN no dataset College, 777×18) e autoencoders | B8 |
| F10a | SVM em áudio (GenAudio/GTZAN) | B9 |
| F10b | Q-learning vs SARSA no CartPole-v1 | B10 |

!!! ex "Ligação ao teu projeto"
    A pasta `ML Comp/` tem o teu trabalho prático (STUDY_GUIDE.md, EVALUATION.md, guião de apresentação) e o `Ensemble_Learning_Titanic_Study_Guide.md`. São úteis para rever ensembles e o pipeline com Titanic, mas são material **teu**, não da equipa docente.

## C2. Método para o Grupo 4 (corrigir código) {{E}}

!!! method "Checklist linha a linha (vale 6 v)"
    1. **Nomes de funções e métodos que não existem**. Padrão típico do docente: inventar nomes parecidos.
        - `df.remove` → `df.drop`;
        - `substitute` → `replace`;
        - `recolumn` → `rename`;
        - `dropping` → `drop`;
        - `histogram()` → `hist()`;
        - `aggregation` → `agg`;
        - `duplicateded` → `duplicated`;
        - `pre-processing` → `preprocessing`;
        - `train_test_` → `train_test_split`;
        - `DecisionTree` → `DecisionTreeClassifier`;
        - `LogistictRegression` → `LogisticRegression`;
        - `best_model_` → `best_estimator_`;
        - `bin_Edges_` → `bin_edges_`.
    2. **Ordem das linhas**: um objeto usado antes de ser criado. Exemplos: o `estimator` do KBinsDiscretizer, `strat_ss`, `best_bg_model`.
    3. **Argumentos trocados ou errados**:
        - `train_test_split(X, y, …)` e **não** `(y, X)`;
        - `fit(X_train, y_train)`, que precisa de **X e y**;
        - `predict(X_test)` e **nunca** `predict(y_test)`;
        - métricas `(y_test, y_pred)` e **nunca** com X.
    4. **Troca de fit / predict**: `model.predict(X_train, y_train)` e `model.fit(X_test)` estão ao contrário (X2).
    5. **Alvo errado**: `y = df['Cabin']` em vez de `df['Survived']` (X4). O alvo **não** pode ficar em X.
    6. **Parâmetros incompatíveis com o modelo**:
        - `LogisticRegression(criterion='gini')`: `criterion` é das árvores;
        - `BaggingClassifier(estimator=strat_ss)`: o estimator tem de ser um **modelo**;
        - `param_grid=estimator` em vez de `param_grid=parameters`.
    7. **Valores impossíveis**: `test_size=1` (X2) significa 1 amostra, ou teste com tudo se for 1.0. Usa 0.2–0.3.
        - `test_size=20` (X6) significa **20 amostras**. Provavelmente queria-se `0.20`; indica a ambiguidade.
    8. **Métrica inadequada**: MAE ou MSE num classificador.
    9. **`inplace`**: `df.drop_duplicates(inplace=False)` sem atribuição não altera o `df`. Corrige para `inplace=True` ou `df = df.drop_duplicates()`.
    10. **Variáveis não definidas**: `df_group` usado sem ser criado (X3, X5); `df.hist()` usado como "matriz de correlação" em vez de `df.corr()` (X4).
    11. Na folha, escreve **apenas a linha corrigida**, com o número dela.

## C3. Método para os V/F justificados (G3)

!!! method "3 passos"
    1. Encontra **a palavra que torna a frase falsa**. Costuma ser um absoluto ("sempre", "todos", "apenas", "incapazes") ou uma troca de conceito (normalização ↔ standardização, precision ↔ recall, linear ↔ logística, RF ↔ RNA, on ↔ off-policy).
    2. Escreve **V/F + uma definição correta + um exemplo ou contra-exemplo**.
    3. Mantém 2–4 linhas. Uma justificação sem definição costuma valer pouco {{INF}}.

# D. Análise das provas anteriores

## D1. Evolução do formato {{EXP}}

| Prova | Data | Estrutura |
|---|---|---|
| X1 2021/22 | 17/12/2021 | G1 paradigmas e CRISP-DM; G2 lacunas (SEMMA, SVM, boxplot); G3 código **Keras**, hiperparâmetros e desequilíbrio; G4 6 V/F (inclui a accuracy de uma matriz de confusão) |
| X2 2022/23 | 05/01/2023 | G1 lacunas (CRISP-DM, clustering, feature eng.); G2 descida do gradiente; G3 V/F (DT vs RF, off-policy, matriz de confusão em RL, n.º de clusters); G4 código breast_cancer (RF); G5 boosting e categórico |
| X3 2023/24 | 14/12/2023 | **Formato atual**: G1 hold-out, SVM, RF; G2 **hiperparâmetros**; G3 não supervisionado com rótulos, precisão, DT vs RNA, bagging vs boosting; G4 **wine** (preparação de dados); G5 regressão, max voting |
| X4 2024/25 | 12/12/2024 | G1 binning, k-fold, gradient boosting, ensembles heterogéneos; G2 **feature engineering**; G3 feature scaling, logística, "RF imita o cérebro", tuning; G4 **titanic** (logística); G5 árvores, SVM |
| X5 Recurso 2024/25 | 16/01/2025 | G1 limpeza, regressão linear, combinação heterogénea, Q-learning/SARSA; G2 **ensembles**; G3 softmax, não supervisionado, parâmetros vs hiperparâmetros, árvores e categóricos; G4 **iris** (preparação de dados); G5 feature eng., RNA |
| X6 2025/26 | 17/12/2025 | G1 normalização/standardização, RF/bagging/boosting, kernel/hiperplano, precision/recall; G2 **reforço** (função valor, SARSA vs Q, aplicação); G3 SVM margem, Lasso, gradiente, regressão linear para sobrevivência; G4 **titanic** (Bagging + GridSearch + StratifiedShuffleSplit); G5 clustering, preparação de dados |

## D2. Frequência de temas (2022/23 → 2025/26) {{PAD}}

| Tema | X2 | X3 | X4 | X5 | X6 | Total (de 5) |
|---|---|---|---|---|---|---|
| Código sklearn/pandas (G4) | ✔ | ✔ | ✔ | ✔ | ✔ | **5** |
| Ensembles | ✔ (boosting) | ✔ | ✔ | ✔ | ✔ | **5** |
| Preparação de dados / FE | ✔ | ✔ (G4) | ✔ | ✔ | ✔ | **5** |
| Métricas / validação | ✔ | ✔ | ✔ | — | ✔ | 4 |
| Clustering / não supervisionado | ✔ | ✔ | — | ✔ | ✔ | 4 |
| Árvores de decisão | ✔ | ✔ | ✔ | ✔ | — | 4 |
| Reforço | ✔ | — | — | ✔ | ✔ (G2) | 3 |
| SVM | — | ✔ | ✔ | — | ✔ | 3 |
| Regressão / GD / Lasso | ✔ (G2) | ✔ | ✔ | ✔ | ✔ | **5** |
| Hiperparâmetros | — | ✔ (G2) | ✔ | ✔ | ✔ (G4) | 4 |
| RNA | — | ✔ (V/F) | — | ✔ | — | 2 |
| Interpretabilidade (SHAP…) | — | — | — | — | — | **0** |

Contagem feita por mim, pergunta a pergunta.

## D3. Padrões observados {{PAD}}

1. **O G4 alterna** entre "preparação de dados" (wine e iris: duplicados, rename, filtros, skew/kurt, groupby, KBinsDiscretizer) e "modelo e avaliação" (breast_cancer, titanic: split, fit/predict, métricas, GridSearch).
    - Em 4 de 5 provas o dataset é um dos usados nas aulas: titanic 2×, wine, iris, breast_cancer.
2. **O G2 é sempre um tema "grande"** com 3 alíneas: definição, comparação ou importância, exemplo prático. Já saíram descida do gradiente, hiperparâmetros, feature engineering, ensembles e reforço.
3. **O G3 testa confusões de conceitos**: normalização/standardização, RF/RNA, linear/logística, on/off-policy, softmax binário/multiclasse.
4. **O G5 tem 4 opções**, muitas vezes duas V e duas F.
5. Os enunciados mantêm os termos em inglês em itálico.

!!! inf "O que pode sair em 2026 (hipóteses)"
    - **G2**: os temas grandes que **ainda não** saíram no G2 são **SVM**, **clustering**, **RNA**, **árvores e poda**, **CRISP-DM e preparação de dados**. Os que saíram recentemente (reforço em 2025, ensembles e FE em 2024) são talvez menos prováveis, mas **não podes excluí-los** {{INF}}.
    - **G4**: muito provavelmente um dataset das aulas (titanic, wine, iris, breast_cancer, ou outros das fichas: churn, College, Advertising). Treina as duas variantes {{INF}}.
    - **Interpretabilidade** (PL7) nunca saiu. Pode estar na matéria de 26/27 por haver uma PL nova, mas isso é incerto {{INF}}.

# E. Preparação ativa

!!! obj "Como usar"
    Faz cada bloco **sem ver** as soluções (E5). Todas as perguntas de E1–E4 são **reais**, das provas indicadas. Os exercícios E4.4–E4.6 são **[treino]**: foram criados com números dos diapositivos.

## E1. Grupo 4 real: corrigir código (X6, 2025/26)

!!! exer "E1 · titanic: Bagging + GridSearch (X6 G4)"
    ```python
    [1]  df = pandas.read_csv("titanic_dataset.csv")
    [2]  X = df.remove(['Survived', 'PassengerID', 'Name', 'Sex', 'Age',
                        'Ticket', 'Cabin', 'Embarked'], axis=1)
    [3]  y = df['Survived']
    [4]  X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_(X, y,
                        test_size=0.30, random_state=2022)
    [5]  dt_model = sklearn.tree.DecisionTree(max_depth=2, random_state=2022)
    [6]  bg_model = sklearn.ensemble.BaggingClassifier(estimator = strat_ss, bootstrap=True)
    [7]  strat_ss = sklearn.model_selection.StratifiedShuffleSplit(n_splits=10, test_size=20,
                        random_state=2022)
    [8]  parameters = {'n_estimators':[10, 40, 60, 80, 100, 160]}
    [9]  grid_bg = sklearn.model_selection.GridSearchCV(estimator=bg_model,
                        param_grid=estimator, cv=strat_ss)
    [10] grid_bg.fit(X_train, y_train)
    [11] best_bg_model.fit(X_train, y_train)
    [12] best_bg_model = grid_bg.best_model_
    [13] best_bg_score = best_bg_model.score(X_test, y_test)
    [14] best_bg_predictions = best_bg_model.predict(y_test)
    [15] print(sklearn.metrics.classification_report(y_test, X_test))
    ```

!!! exer "E1b · titanic: regressão logística (X4 G4)"
    ```python
    [1]  df = pd.read_csv('titanic_dataset.csv')
    [2]  print(df.isna().any())
    [3]  corr_matrix = df.hist(numeric_only=True)
    [4]  x = df.drop(['Survived', 'Age', 'PassId', 'Name', 'Ticket', 'Cabin', 'Embarked', 'Sex'], axis=1)
    [5]  y = df['Cabin'].to_frame()
    [6]  x_train, x_test, y_train, y_test = train_test_split(y, x, test_size=0.25)
    [7]  model = LogistictRegression(criterion='gini')
    [8]  model.fit(x_train)
    [9]  print(model.intercept_)
    [10] inferences = model.predict(y_test)
    [11] print(confusion_matrix(x_test, inferences))
    [12] print(accuracy_score(y_test, inferences))
    [13] print(mean_absolute_error(x_train, y_train))
    ```

## E2. Grupos 3 e 5 reais (V/F)

!!! exer "E2.1 · X6 G3: V/F justificado"
    1. O objetivo de um SVM (setosa vs versicolor) é o hiperplano que **maximiza a margem** entre os pontos mais próximos das duas classes.
    2. Com 100 colunas, das quais só 5 afetam o preço, o **Lasso (L1)** é o mais adequado, porque elimina os coeficientes das 95 irrelevantes.
    3. O gradiente indica a direção em que o erro **cresce** mais depressa, e os pesos atualizam-se na direção oposta.
    4. Para prever a sobrevivência a partir da idade e da tarifa, o mais adequado é a **regressão linear**, por o alvo ser contínuo.

!!! exer "E2.2 · X4 G3 e X5 G3: V/F justificado"
    1. O feature scaling normaliza a gama das variáveis independentes. (X4)
    2. A Random Forest imita o funcionamento do cérebro. (X4)
    3. O tuning de hiperparâmetros é feito apenas uma vez. (X4)
    4. O softmax é usado para classificação binária. (X5)
    5. As árvores de decisão são incapazes de lidar com dados categóricos. (X5)
    6. Os hiperparâmetros controlam o treino; os parâmetros são aprendidos a partir dos dados. (X5)

!!! exer "E2.3 · X6 G5: escolha V/F (um erro anula um acerto)"
    **Q1, clustering**:

    - (a) O DBSCAN não exige k e permite detetar anomalias.
    - (b) O K-means usa medóides.
    - (c) No elbow, k é sempre o ponto de redução máxima.
    - (d) O hierárquico exige k.

    **Q2, preparação de dados**:

    - (a) O one-hot dá a cada categoria um inteiro único e preserva a ordem.
    - (b) O binning adiciona informação.
    - (c) A normalização é melhor para dados gaussianos.
    - (d) A feature selection reduz a dimensionalidade e pode reduzir o overfitting.

## E3. Grupos 1 e 2 reais

!!! exer "E3.1 · Lacunas X6 G1"
    1. "Transformar valores num intervalo, geralmente [0,1]: ______; média 0 e desvio 1: ______."
    2. "O algoritmo ______ recorre a ______ para treinar árvores independentes, enquanto o XGBoost usa ______."
    3. "Nas SVM, com dados não separáveis, recorre-se a um ______ para projetar os dados num espaço de dimensão superior e encontrar um ______."
    4. "Um modelo de ______ avalia-se com a matriz de confusão; VP/previstos positivos = ______; VP/realmente positivos = ______."

!!! exer "E3.2 · Lacunas X4 G1 e X5 G1"
    1. "A ______ de dados recorre à discretização para reduzir os valores de um atributo ______, dividindo-o em intervalos de igual ______." (X4)
    2. "A ______ é uma técnica que ______ o conjunto de dados em ______ subconjuntos para treinar e testar várias vezes." (X4)
    3. "Na RL (reforço), o ______ segue uma aprendizagem ______ (atualiza com a melhor ação futura); o ______ segue uma aprendizagem ______." (X5)

!!! exer "E3.3 · G2 de desenvolvimento (escolhe um e escreve em 15 min)"
    - **X6**: (1) função valor; (2) SARSA vs Q-learning (on/off-policy); (3) uma aplicação real do Q-learning.
    - **X5**: Ensemble learning: (a) definição e motivação; (b) bagging vs boosting; (c) caso prático.
    - **X3**: Hiperparâmetros: (a) conceito; (b) importância do tuning; (c) dois métodos.
    - **X2**: Descida do gradiente: (a) porque converge lentamente ou não converge; (b) 2 algoritmos que a usam.

## E4. Cálculos

!!! exer "E4.1 · Matriz de confusão (X1)"
    Matriz [[50, 10], [5, 100]] (linhas = real; a 1.ª classe é a positiva). Calcula a accuracy, a precision, o recall e o F1 da classe positiva.

!!! exer "E4.2 · Gini [T4]"
    Confirma 1 − (105/144)² − (39/144)² e explica como se obtém o Gini ponderado de um atributo.

!!! exer "E4.3 · Métricas de regressão [PL2]"
    Erros (2, −2, 0, 4). Calcula MAE, MSE e RMSE.

!!! exer "E4.4 · Voting [treino]"
    - Três classificadores dão P(A) = 0,9, 0,4 e 0,45.
    - Qual é a decisão por hard voting? E por soft voting?

!!! exer "E4.5 · Q-learning [treino]"
    - Q(s,a) = 2, r = 1, γ = 0,9, maxₐ' Q(s',a') = 5.
    - Calcula o novo Q com α = 0,1, com α = 1 e com α = 0.

!!! exer "E4.6 · Normalização [treino]"
    Valores (10, 20, 30, 40, 50). Calcula a normalização min-max de 40 e o z-score de 40 (com σ populacional).

## E5. Soluções (propostas, não oficiais)

<details class="sol" markdown="1"><summary>Solução E1 (X6 G4)</summary>

| Linha | Correção |
|---|---|
| [2] | `df.drop([...], axis=1)`. Não existe `remove` em DataFrames. A coluna do dataset Titanic chama-se normalmente `PassengerId`; confirma no CSV da aula |
| [4] | `sklearn.model_selection.train_test_split(X, y, test_size=0.30, random_state=2022)` |
| [5] | `sklearn.tree.DecisionTreeClassifier(max_depth=2, random_state=2022)` |
| [6] | `BaggingClassifier(estimator=dt_model, bootstrap=True)`: o estimator tem de ser o modelo base, e não o splitter |
| [7] | `test_size=0.20` (com `20` seriam 20 amostras); e define `strat_ss` **antes** de o usar em [9] |
| [9] | `GridSearchCV(estimator=bg_model, param_grid=parameters, cv=strat_ss)` |
| [11]/[12] | Trocar a ordem e usar `best_bg_model = grid_bg.best_estimator_`. Com `refit=True` já está treinado, por isso o `fit` em [11] é redundante |
| [14] | `best_bg_model.predict(X_test)` |
| [15] | `classification_report(y_test, best_bg_predictions)` |

Nota: remover `Sex` e `Age` não é erro sintático. Retirar atributos úteis é uma escolha de modelação, e a correção dela depende do enunciado.
</details>

<details class="sol" markdown="1"><summary>Solução E1b (X4 G4)</summary>

| Linha | Correção |
|---|---|
| [3] | `corr_matrix = df.corr(numeric_only=True)`. O `hist` desenha histogramas e não calcula correlações |
| [4] | `'PassId'` → `'PassengerId'`, o nome usual da coluna |
| [5] | `y = df['Survived']`: o alvo é a sobrevivência |
| [6] | `train_test_split(x, y, test_size=0.25)` (a ordem é X, y) |
| [7] | `LogisticRegression()`. O nome tinha um erro, e `criterion='gini'` não existe neste modelo (é das árvores) |
| [8] | `model.fit(x_train, y_train)` |
| [10] | `model.predict(x_test)` |
| [11] | `confusion_matrix(y_test, inferences)` |
| [13] | Remover a linha, ou usar uma métrica de classificação. O MAE é de regressão, e `(x_train, y_train)` não são (y_true, y_pred) |
</details>

<details class="sol" markdown="1"><summary>Solução E2.1–E2.3</summary>

**E2.1**

1. **V**: os vetores de suporte definem a margem máxima [T9].
2. **V**: o L1 pode anular coeficientes, o que é seleção de atributos [T3, p. 21]. Ressalva: não há garantia de que anule exatamente aquelas 95.
3. **V**: é a regra de atualização θ := θ − α∇J [T3].
4. **F**: o alvo é binário, por isso é classificação (regressão logística, árvores…).

**E2.2**

1. **V**: o feature scaling põe as variáveis em escalas comparáveis (normalização ou standardização) [T2b, p. 18].
2. **F**: isso descreve as RNA; o RF é um ensemble de árvores com bagging [T5].
3. **F**: o tuning é iterativo e repete-se quando os dados ou o modelo mudam.
4. **F**: o softmax é para multiclasse; no caso binário usa-se a sigmoide [T6, p. 17].
5. **F**: as árvores dividem por categorias (ID3, C4.5). O sklearn exige encoding.
6. **V** [PL5].

**E2.3**

- Q1: (a) **V**, (b) **F**, (c) **F**, (d) **F**.
- Q2: (a) **F**, (b) **F**, (c) **F**, (d) **V**.
</details>

<details class="sol" markdown="1"><summary>Solução E3 (lacunas e tópicos do G2)</summary>

**E3.1**

1. Normalização (min-max); standardização (z-score).
2. Random Forest; bagging; boosting.
3. Kernel (truque do kernel); hiperplano.
4. Classificação; precision; recall (sensibilidade).

**E3.2**

1. Binning (discretização); contínuo; largura (ou frequência, conforme a estratégia).
2. Validação cruzada (k-fold); divide (particiona); k.
3. Q-learning; off-policy; SARSA; on-policy.

**E3.3**: tópicos de resposta.

- **X6**:
    - V(s) e Q(s,a) são o retorno esperado descontado;
    - o SARSA usa a ação efetivamente tomada (on-policy), o Q-learning usa o max (off-policy);
    - aplicação: navegação de robôs ou jogos, com justificação.
- **X5**:
    - um ensemble combina vários modelos para reduzir a variância e/ou o viés e generalizar melhor;
    - bagging: paralelo, bootstrap, voto ou média, reduz a variância (RF); boosting: sequencial, corrige erros, reduz o viés (AdaBoost, XGBoost);
    - exemplos: fraude, crédito, diagnóstico.
- **X3**:
    - os hiperparâmetros são definidos antes do treino;
    - o tuning evita underfitting e overfitting e melhora a generalização;
    - métodos: GridSearchCV (exaustivo) e RandomizedSearchCV (amostragem aleatória), sempre com validação cruzada.
- **X2**: ver a caixa "Porque é que a GD converge mal" em B4. Algoritmos que a usam: regressão linear e logística, RNA.

Respostas propostas por mim.
</details>

<details class="sol" markdown="1"><summary>Solução E4</summary>

- **E4.1.**
    - Accuracy = 150/165 = **0,909**.
    - Precision = 50/(50+5) = **0,909**. A coluna "previsto +" tem 50 VP e 5 FP.
    - Recall = 50/(50+10) = **0,833**.
    - F1 = 2·0,909·0,833/(0,909+0,833) = **0,870**.
- **E4.2.** 105/144 = 0,729 e 0,729² = 0,532; 39/144 = 0,271 e 0,271² = 0,073; 1 − 0,605 = **0,395**.
    - O Gini ponderado é Σ (nₖ/n)·Giniₖ sobre os nós filhos.
- **E4.3.** MAE = (2+2+0+4)/4 = **2**; MSE = (4+4+0+16)/4 = **6**; RMSE = √6 ≈ **2,45**.
- **E4.4.**
    - Hard: votos A, B, B, logo **B**.
    - Soft: média de P(A) = (0,9+0,4+0,45)/3 = 0,583, logo **A**.
- **E4.5.** O alvo é 1 + 0,9·5 = 5,5.
    - α = 0,1: 2 + 0,1·(5,5 − 2) = **2,35**.
    - α = 1: **5,5** (o valor antigo é substituído).
    - α = 0: **2** (não muda).
- **E4.6.**
    - Min-max: (40 − 10)/(50 − 10) = **0,75**.
    - μ = 30; σ² = (400+100+0+100+400)/5 = 200, logo σ = 14,14; z = (40 − 30)/14,14 = **0,71**.
</details>

# F. Revisão rápida

## F1. Fórmulas e definições numa página

| Conceito | Fórmula / definição |
|---|---|
| Min-max | (x − min)/(max − min), em [0,1] |
| Z-score | (x − μ)/σ, com μ = 0 e σ = 1 |
| Accuracy / Precision / Recall | (VP+VN)/N · VP/(VP+FP) · VP/(VP+FN) |
| F1 | 2PR/(P+R) |
| Especificidade | VN/(VN+FP) |
| MAE / MSE / RMSE | média de \|e\| · média de e² · √MSE |
| Regressão linear | h = θ₀ + Σθⱼxⱼ; J = (1/2m)Σ(h − y)² |
| Descida do gradiente | θ := θ − α·∇J (α pequeno = lento; α grande = diverge) |
| Sigmoide | 1/(1 + e⁻ᶻ), com limiar 0,5 |
| Lasso / Ridge | +λΣ\|θ\| (anula coeficientes) · +λΣθ² (encolhe) |
| Gini | 1 − Σpₖ² (escolhe-se o menor ponderado) |
| Cost-complexity | Rα(T) = R(T) + α\|T\| (`ccp_alpha`) |
| SVM | margem máxima; hinge max(0, 1 − y·f(x)); RBF exp(−γ‖x − x'‖²) |
| OvO | n(n−1)/2 classificadores |
| Retorno | G = Σγⁱrᵢ |
| Q-learning | Q ← Q + α[r + γ·max Q(s',·) − Q] (off-policy) |
| SARSA | Q ← Q + α[r + γ·Q(s',a') − Q] (on-policy) |
| OOB | cerca de 1/3 dos exemplos fica fora de cada bootstrap |

## F2. Pares que o exame confunde

| Par | Diferença |
|---|---|
| Normalização vs standardização | [0,1] vs μ = 0, σ = 1 (gaussiana) |
| Label vs one-hot | Inteiro com ordem vs colunas binárias sem ordem |
| Precision vs recall | Dos previstos vs dos reais |
| Classificação vs regressão | Alvo discreto vs contínuo (linear ≠ logística) |
| Parâmetro vs hiperparâmetro | Aprendido vs definido antes |
| Pré-poda vs pós-poda | `max_depth`, `min_samples_*` vs `ccp_alpha` |
| Bagging vs boosting | Paralelo, variância vs sequencial, viés |
| Hard vs soft voting | Votos vs média de probabilidades |
| RF vs RNA | Ensemble de árvores vs inspirada no cérebro |
| K-means vs K-medoids | Centróide (média) vs medóide (ponto real) |
| K-means vs DBSCAN | Exige k, esférico vs densidade, sem k, deteta ruído |
| Sigmoide vs softmax | Binária vs multiclasse |
| Q-learning vs SARSA | Off-policy (max) vs on-policy (ação real) |
| Lasso vs Ridge | Zera coeficientes vs encolhe-os |

## F3. API sklearn/pandas: a forma correta

```python
df = pd.read_csv('x.csv'); df.isna().sum(); df.duplicated().sum()
df = df.drop_duplicates()                     # ou inplace=True
df = df.rename(columns={'a': 'b'})
df = df.drop(['col1', 'col2'], axis=1)
df['c'] = df['c'].replace(['B', 'M'], [0, 1])
df.corr(numeric_only=True); df['x'].hist(); df['x'].skew(); df['x'].kurt()
df.groupby('Class').mean(); df.groupby('A').agg(pd.Series.mode)
est = KBinsDiscretizer(n_bins=3, encode='ordinal', strategy='quantile')   # 'uniform' = largura igual
df['x_bin'] = est.fit_transform(df[['x']]); est.bin_edges_[0]
X = df.drop('y', axis=1); y = df['y']
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42)
m = DecisionTreeClassifier(max_depth=3).fit(X_tr, y_tr); y_pred = m.predict(X_te)
accuracy_score(y_te, y_pred); confusion_matrix(y_te, y_pred); classification_report(y_te, y_pred)
cv = StratifiedShuffleSplit(n_splits=10, test_size=0.2, random_state=42)
bg = BaggingClassifier(estimator=DecisionTreeClassifier(), bootstrap=True)
gs = GridSearchCV(estimator=bg, param_grid={'n_estimators': [10, 50]}, cv=cv).fit(X_tr, y_tr)
best = gs.best_estimator_; gs.best_params_; gs.best_score_
cross_val_score(m, X, y, cv=10, scoring='f1_macro')
```

## F4. Lista de verificação antes do exame

- [ ] Sei corrigir o G4 de X6 e de X4 sem olhar.
- [ ] Sei definir com exemplo: feature engineering, hiperparâmetro, ensemble, função valor.
- [ ] Sei distinguir os 14 pares de F2.
- [ ] Sei calcular as métricas a partir de uma matriz 2×2.
- [ ] Sei escrever as fórmulas do Q-learning e do SARSA e explicar on/off-policy.
- [ ] No G5, deixo em branco o que não sei (um erro anula um acerto).
