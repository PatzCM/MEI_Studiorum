# A. Orientação

!!! obj "O que este dossier te dá"
    - O **formato exato** do teste, visto em duas provas: 16 escolhas múltiplas (8 valores), uma gramática de atributos (5) e uma transformação de AST em Lark (7).
    - A matéria dos 9 notebooks em blocos curtos, com prioridade marcada.
    - As duas provas resolvidas, com as perguntas separadas das respostas.
    - Para treinar a sério, usa o **[EG Arcade](EG%20Arcade.html)**: tem mais casos, exercícios infinitos e o teste simulado de 2 horas.

## A1. Informação da prova

| Item | Valor | Origem |
|---|---|---|
| Teste | **Terça-feira, 5/1/2027, 14:00** | {{EXP}} [S] |
| Exame | 26/1/2027 | {{EXP}} [S] |
| Classificação | Teste 50 % + projeto 50 %, ambos obrigatórios, **mínimo de 10** em cada | {{EXP}} [S] |
| Projeto | Relatório do TP2 a 14/1, apresentações a 15/1 | {{EXP}} [S] |
| Duração e língua | **2 horas**, 20 valores, em **inglês** | {{PAD}} [X1, X2] |
| Pergunta 1 | 16 escolhas múltiplas × 0,5. Cada errada desconta 20 %, ou seja, 0,1 | {{PAD}} [X1, X2] |
| Pergunta 2 | Gramática de atributos em LarkAG: a) 0,7 · b) 0,7 · c) 1,5 · d) 1,5 · e) 0,6 | {{PAD}} [X1, X2] |
| Pergunta 3 | Mini-linguagem em Lark: a) gramática 2 · b) AST 0,5 · c) e d) transformação e validação, 2 + 2,5 | {{PAD}} [X1, X2] |

!!! key "Nunca deixes uma escolha múltipla em branco"
    Responder ao calhas vale, em média, 0,25 × 0,5 − 0,75 × 0,1 = **+0,05**. Se conseguires excluir uma opção, sobe para 1/3 × 0,5 − 2/3 × 0,1 = **+0,1**. Em branco vale 0.

## A2. Códigos das fontes

| Código | Fonte |
|---|---|
| NB1–NB9 | Notebooks teóricos: NB1 introdução · NB2 linguagens regulares · NB3 análise léxica · NB4 linguagens independentes do contexto · NB5 análise sintática · NB6 análise semântica e gramáticas de atributos · NB7 qualidade · NB8 representações intermédias e análise estática · NB9 ferramentas e IDE |
| EX1–EX6 | Notebooks de exercícios: EX1 regulares · EX2 Ply e Lark · EX3 travessias de AST · EX4 LarkAG · EX5 qualidade · EX6 grafos e análise |
| X1 | Teste modelo 2025/26 |
| X2 | Teste 2025/26 (época normal) |
| S | [Página da UC](https://nmacedo.github.io/EG/) |

!!! miss "O que não encontrei ou não pude confirmar"
    - **Não há soluções oficiais** das duas provas. As respostas são minhas, justificadas com os notebooks. Todo o código foi executado.
    - **Não sei se há consulta.** Nem as provas nem a página da UC o dizem. Pergunta à equipa docente.
    - As duas provas são do mesmo ano letivo. O formato pode mudar este ano.
    - Nunca vi sair tabelas LL/LR, cálculo de métricas, contas com intervalos nem o NB9. Estão nos notebooks deste ano, por isso podem sair.

## A3. Mapa global

<figure>
<svg width="720" height="290" viewBox="0 0 720 290" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Noto Sans, Arial" font-size="12">
<g fill="#eef4ff" stroke="#1f5fbf" stroke-width="2"><rect x="10" y="20" width="130" height="64" rx="8"/><rect x="195" y="20" width="130" height="64" rx="8"/><rect x="380" y="20" width="130" height="64" rx="8"/></g>
<rect x="565" y="20" width="145" height="64" rx="8" fill="#ecf8f1" stroke="#1d7a46" stroke-width="2"/>
<g text-anchor="middle"><g font-weight="bold" font-size="13"><text x="75" y="46">Análise léxica</text><text x="260" y="46">Análise sintática</text><text x="445" y="46">Análise semântica</text><text x="637" y="46">Usar a árvore</text></g>
<text x="75" y="66">NB2, NB3</text><text x="260" y="66">NB4, NB5</text><text x="445" y="66">NB6</text><text x="637" y="66">NB6, NB8</text>
<g fill="#555" font-size="11"><text x="167" y="44">tokens</text><text x="352" y="44">árvore</text><text x="537" y="38">árvore</text><text x="537" y="68">anotada</text></g></g>
<g stroke="#444" stroke-width="2"><line x1="141" y1="52" x2="188" y2="52"/><line x1="326" y1="52" x2="373" y2="52"/><line x1="511" y1="52" x2="558" y2="52"/></g>
<g fill="#444"><path d="M194 52l-9-5v10z"/><path d="M379 52l-9-5v10z"/><path d="M564 52l-9-5v10z"/></g>
<g fill="#fff3ea" stroke="#b5470b" stroke-width="2"><rect x="10" y="125" width="222" height="72" rx="8"/><rect x="249" y="125" width="222" height="72" rx="8"/><rect x="488" y="125" width="222" height="72" rx="8"/></g>
<g><text x="22" y="147" font-weight="bold">Pergunta 2 · 5 valores</text><text x="22" y="166">Gramáticas de atributos</text><text x="22" y="184" fill="#555">NB6.4, EX4</text>
<text x="261" y="147" font-weight="bold">Pergunta 3 · 7 valores</text><text x="261" y="166">Gramática, AST, transformações</text><text x="261" y="184" fill="#555">NB6.3, EX2, EX3</text>
<text x="500" y="147" font-weight="bold">Pergunta 1 · 8 valores</text><text x="500" y="166">Um pouco de tudo</text><text x="500" y="184" fill="#555">NB1 a NB8</text></g>
<rect x="10" y="220" width="700" height="56" rx="8" fill="#f7f8fb" stroke="#777"/>
<text x="22" y="243"><tspan font-weight="bold">À volta da linguagem:</tspan> qualidade e métricas (NB7) · ferramentas, LSP, agentes (NB9)</text><text x="22" y="263" fill="#555">Na pergunta 1 saiu sempre uma de qualidade. O NB9 ainda não saiu.</text>
</svg>
<figcaption>Da sequência de caracteres à análise do programa, e onde cada parte entra no teste.</figcaption>
</figure>

| Tema | Prioridade | Evidência |
|---|---|---|
| Gramáticas de atributos: classificar, ordenar, anotar, estender, condições | {{E}} | Pergunta 2 de X1 e X2; mais 2 e 3 escolhas múltiplas |
| Lark: gramática, AST, Transformer, Interpreter | {{E}} | Pergunta 3 de X1 e X2 |
| SDT e AST | {{E}} | 5 perguntas em X1, 4 em X2 |
| Grafos de programa (fluxo de controlo e de dados) | {{E}} | 2 perguntas em cada prova |
| Análise estática: aproximação, estática e dinâmica | {{E}} | 2 perguntas em cada prova |
| Pipeline, linguagens regulares, gramáticas e ambiguidade | {{I}} | 4 perguntas em cada prova |
| Fatores de qualidade | {{I}} | 1 pergunta em cada prova |
| Parsing LL e LR (FIRST, FOLLOW, conflitos) | {{I}} | NB5 é longo; nunca saiu uma tabela |
| Métricas, intervalos, LSP | {{C}} | NB7, NB8, NB9; nunca saíram |

## A4. Como estudar

1. Faz o teste modelo no [Arcade](EG%20Arcade.html#teste), sem ajuda. Ficas a saber onde estás.
2. Lê B6 e B7 e treina a pergunta 2. Depois a pergunta 3. Juntas valem 12 valores e repetem-se muito.
3. Lê o resto da parte B aos poucos e testa cada tema com escolhas múltiplas.
4. Na última semana, faz o X2 em papel, em 2 horas.
5. Na véspera, lê só a parte F.

**Tempo no teste (sugestão minha):** pergunta 1 em 25–30 min, pergunta 2 em 35, pergunta 3 em 45, rever em 10–15.

# B. Explicação por tema

## B1. Linguagens e o caminho de um texto {{I}}

!!! def "Linguagem formal [NB1]"
    Um conjunto de palavras construídas a partir de um alfabeto, definido matematicamente. Uma linguagem de computador tem sintaxe rigorosa e semântica sem ambiguidade, ao contrário de uma língua natural.

| Fase | Entra | Sai | Apanha erros como |
|---|---|---|---|
| Léxica | caracteres | tokens | símbolo que não existe |
| Sintática | tokens | árvore | falta um parêntese |
| Semântica | árvore | árvore anotada com tipos, âmbitos e ligações | variável não declarada, tipos errados |
| Transformação, análise, tradução | árvore anotada | valor, relatório, outro código | depende do objetivo |

**Front end** = compreender a linguagem de origem. **Back end** = produzir o resultado.

| Tipo de Chomsky | Linguagem | Máquina que a reconhece | Exemplo |
|---|---|---|---|
| 3 | regular | autómato finito | identificadores |
| 2 | independente do contexto | autómato de pilha | aⁿbⁿ, parênteses |
| 1 | dependente do contexto | linearmente limitado | aⁿbⁿcⁿ |
| 0 | recursivamente enumerável | máquina de Turing | |

Cada tipo inclui o de cima: toda a linguagem regular é também independente do contexto.

## B2. Linguagens regulares {{I}}

Expressões regulares, DFA, NFA e ε-NFA reconhecem **exatamente as mesmas** linguagens [NB2].

| De → para | Como | Cuidado |
|---|---|---|
| RE → ε-NFA | construção de Thompson | |
| NFA → DFA | construção por subconjuntos | até 2ⁿ estados |
| ε-NFA → RE | eliminação de estados | |
| DFA → DFA mínimo | juntar estados equivalentes | é único (a menos dos nomes) |

Para saber se duas expressões são equivalentes: converte as duas em DFA mínimos e vê se são iguais.

!!! ex "Subconjuntos: cadeias de bits cujo penúltimo símbolo é 1 [NB2]"
    NFA: q0 fica em q0 com 0 e 1 e vai para q1 com 1; q1 vai para q2 (final) com 0 e 1.

    | Estado do DFA | com 0 | com 1 |
    |---|---|---|
    | `→ {q0}` | `{q0}` | `{q0, q1}` |
    | `{q0, q1}` | `{q0, q2}` | `{q0, q1, q2}` |
    | `* {q0, q2}` | `{q0}` | `{q0, q1}` |
    | `* {q0, q1, q2}` | `{q0, q2}` | `{q0, q1, q2}` |

    São finais (*) os conjuntos que contêm q2.

!!! warn "O que um autómato finito não faz"
    Não conta sem limite, porque só se lembra do estado em que está. Por isso não reconhece aⁿbⁿ nem parênteses encaixados. As *backreferences* das bibliotecas de expressões regulares já saem das linguagens regulares.

**Análise léxica [NB3].** Cada token tem um tipo, um valor e uma posição. Junta-se os padrões numa só expressão regular. Quando há dúvida é preciso uma regra de prioridade: por exemplo, uma palavra-chave deve ganhar a um identificador.

## B3. Gramáticas independentes do contexto {{I}}

!!! def "Gramática independente do contexto [NB4]"
    Terminais, não terminais, produções e um símbolo inicial. Cada produção tem **um único não terminal** do lado esquerdo.

- **Ambígua:** existe pelo menos uma palavra com duas árvores diferentes (o mesmo que duas derivações à esquerda, ou duas à direita). Ter várias derivações para a mesma árvore **não** é ambiguidade.
- **Ambiguidade inerente:** há linguagens em que todas as gramáticas são ambíguas, como {aⁱbʲcᵏ | i = j ou j = k}.
- **Autómato de pilha:** autómato finito com uma pilha. Reconhece exatamente as linguagens independentes do contexto, mas precisa de ser **não determinista**: aqui o determinismo perde expressividade.

!!! ex "Precedência e associatividade pela forma da gramática"
        e : e "+" t | t        # + liga menos e associa à esquerda
        t : t "*" f | f        # * fica mais fundo, por isso liga mais
        f : INT | "(" e ")"
    Recursão à esquerda → associa à esquerda. Recursão à direita → associa à direita. A versão `e : e "+" e | e "*" e | INT` é ambígua.

## B4. Parsing LL e LR {{I}}

| | LL(1), de cima para baixo | LR, de baixo para cima |
|---|---|---|
| Derivação | à esquerda | à direita, ao contrário |
| Decide | que produção expandir, com 1 token de avanço | *shift* ou *reduce* |
| Recursão à esquerda | proibida | funciona bem |
| Conflitos | FIRST/FIRST, FIRST/FOLLOW | shift/reduce, reduce/reduce |
| Na prática | escreve-se à mão (descida recursiva) | gera-se (Ply, Lark LALR) |

!!! method "FIRST, FOLLOW e a condição LL(1) [NB5]"
    1. **FIRST(α):** terminais por que pode começar o que sai de α. Inclui ε se α pode desaparecer.
    2. **FOLLOW(inicial)** contém `$`.
    3. Em `a → … b β`: junta FIRST(β) sem ε a FOLLOW(b). Se β pode desaparecer, ou não existe, junta também FOLLOW(a).
    4. É LL(1) se, para cada não terminal, os FIRST das alternativas não se cruzam e, quando uma alternativa pode dar ε, os FIRST das outras não cruzam o FOLLOW.

!!! ex "Uma gramática de listas, antes e depois [NB5]"
        list     : "[" elements "]" | "[" "]"
        elements : INT | INT "," elements
    Conflitos FIRST/FIRST nas duas regras: as alternativas começam pelo mesmo símbolo. Põe-se o começo em evidência:

        list          : "[" rest_list
        rest_list     : elements "]" | "]"
        elements      : INT rest_elements
        rest_elements : "," elements | ε

    | | FIRST | FOLLOW |
    |---|---|---|
    | list | [ | $ |
    | rest_list | INT, ] | $ |
    | elements | INT | ] |
    | rest_elements | `,` e ε | ] |

    `rest_elements` pode dar ε: compara-se FIRST `,` com FOLLOW `]`. Não se cruzam, logo é LL(1).

!!! ex "Shift-reduce de 1 + 2 * 3 [NB5]"
    Gramática: `e → e + t | t`, `t → t * f | f`, `f → INT`.

    | Pilha | Falta ler | Ação |
    |---|---|---|
    | | INT + INT * INT $ | shift |
    | INT | + INT * INT $ | reduce até `e` (f, t, e) |
    | e | + INT * INT $ | shift, shift |
    | e + INT | * INT $ | reduce até `t` (f, t) |
    | **e + t** | * INT $ | **shift**: `*` não está em FOLLOW(e) |
    | e + t * INT | $ | reduce `f` |
    | e + t * f | $ | reduce `t → t * f` |
    | e + t | $ | reduce `e → e + t` |

    No estado a negrito, LR(0) tem um conflito shift/reduce. SLR(1) resolve-o com o FOLLOW.

**Famílias:** LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ LR(1), quanto às gramáticas que aceitam. O Ply é LALR(1). Num conflito shift/reduce faz *shift*; num reduce/reduce escolhe a regra definida primeiro. O Lark usa **Earley** por omissão, que aceita qualquer gramática, incluindo ambíguas.

## B5. SDT e AST {{E}}

| | SDT (tradução dirigida pela sintaxe) | Baseada em AST |
|---|---|---|
| Quando corre a semântica | durante o parsing (em LR, em cada *reduce*) | depois, sobre a árvore |
| Passagens | uma só | as que forem precisas |
| Vantagem | eficiente, simples para casos pequenos | modular, separa parsing de semântica |
| Problema | acoplada à gramática; herdados difíceis em LR | mais memória e mais código |

!!! def "AST"
    Árvore que guarda só a estrutura com significado. Deita fora pontuação, parênteses e palavras-chave que já cumpriram o seu papel.

!!! warn "Porque é que os herdados são difíceis em SDT?"
    Em parsing de baixo para cima, a ação corre no *reduce*, quando os filhos **já** foram processados. Um herdado tinha de estar pronto **antes** deles. Foi a pergunta 1(k) de X1.

**Tabela de símbolos [NB6]:** associa cada nome ao que se sabe dele (tipo, valor, inicializado). Com âmbitos encaixados usa-se uma pilha: ao entrar, empilha; ao sair, desempilha; a procura vai do âmbito mais interno para o mais externo.

## B6. Transformar árvores com Lark {{E}}

| | Ordem | O que acontece à árvore | Usa para |
|---|---|---|---|
| **Transformer** | de baixo para cima | cada nó é trocado pelo valor devolvido | avaliar, construir dicionários e listas |
| **Visitor** | `visit()` de baixo para cima, `visit_topdown()` ao contrário | fica igual | recolher informação |
| **Interpreter** | de cima para baixo, e tu decides quando visitar os filhos | fica igual | contexto, âmbitos, ciclos, validação |

!!! key "Como escolher em 5 segundos"
    “Devolve um valor, um dicionário, uma lista” → **Transformer**. “Verifica se…” → **Interpreter** com uma lista de erros.

Exemplo completo, executado:

<pre class="long"><code>from lark import Lark, Transformer
from lark.visitors import Interpreter

G = r"""
start : stmt*
stmt  : "let" ID "=" expr ";"   -&gt; decl
      | "print" expr ";"        -&gt; show
?expr : expr "+" atom           -&gt; add
      | atom
?atom : INT                     -&gt; num
      | ID                      -&gt; var
ID  : /[a-z]+/
INT : /[0-9]+/
%import common.WS
%ignore WS
"""

class Calc(Transformer):              # de baixo para cima: cada nó vira um valor
    def __init__(self):
        super().__init__()
        self.env, self.out = {}, []
    def num(self, c):  return int(c[0])
    def var(self, c):  return self.env[str(c[0])]
    def add(self, c):  return c[0] + c[1]
    def decl(self, c): self.env[str(c[0])] = c[1]
    def show(self, c): self.out.append(c[0])
    def start(self, c): return self.out

class Check(Interpreter):             # de cima para baixo: eu escolho a ordem
    def __init__(self):
        self.known, self.errors = set(), []
    def decl(self, tree):
        name, expr = tree.children
        self.visit(expr)                    # primeiro a expressão...
        self.known.add(str(name))           # ...e só depois a declaração
    def var(self, tree):
        if str(tree.children[0]) not in self.known:
            self.errors.append(f"{tree.children[0]}: não declarada")

parser = Lark(G, parser="lalr")
tree = parser.parse("let x = 1 + 2; let y = x + 4; print y;")
print(Calc().transform(tree))         # [7]

check = Check()
check.visit(parser.parse("let x = x + 1; print z;"))
print(check.errors)                   # ['x: não declarada', 'z: não declarada']</code></pre>

**Regras do Lark que contam no teste**

- Regras em minúsculas, terminais em MAIÚSCULAS. A regra inicial é `start`.
- Os literais anónimos (`"{"`, `"let"`) **não aparecem** na árvore. Os terminais com nome aparecem.
- `?regra` desaparece quando só tem um filho. `-> nome` muda o nome do nó.
- `x ("," x)*` é uma lista com vírgulas. `x*` e `x+` metem os filhos diretamente no nó.
- `%ignore WS` para os espaços.
- Num Transformer, um método com o nome de um **terminal** converte o token: `INT = int`.
- Num Interpreter, se definires um método para um nó, os filhos só são visitados se chamares `self.visit_children(tree)` ou `self.visit(filho)`.

## B7. Gramáticas de atributos {{E}}

!!! def "Gramática de atributos [NB6]"
    Uma gramática independente do contexto em que cada símbolo tem **atributos** e cada produção tem **regras** que os calculam. Podem juntar-se condições de contexto. É **declarativa**: diz quanto vale cada atributo, não a ordem de cálculo.

| | Sintetizado | Herdado |
|---|---|---|
| A informação | sobe | desce ou vem de um irmão |
| A equação está | na produção em que o símbolo está à **esquerda** | na produção em que o símbolo está à **direita** |
| Depende de | filhos (e de herdados do próprio) | pai e irmãos |
| Exemplo | valor, tipo, lista, contagem | contexto, âmbito, base, apelido |

**Ordem de avaliação.** Desenha uma seta de cada atributo para os que precisam dele. Uma ordem válida é qualquer **ordenação topológica** desse grafo. Se houver um ciclo, a gramática não está bem definida.

| Classe | Condição | Avalia-se |
|---|---|---|
| S-atribuída | só sintetizados | de baixo para cima, durante parsing LR |
| L-atribuída | cada herdado depende só do pai e de irmãos **à esquerda** | numa passagem da esquerda para a direita |

Toda a S-atribuída é L-atribuída.

### Sintaxe do LarkAG

Exemplo clássico, executado: o número vem antes da base, e a base tem de chegar a todos os algarismos.

<pre class="long"><code>SA(num)    { val : int }
SA(digits) { val : int }
IA(digits) { radix : int }
SA(digit)  { val : int }
SA(base)   { radix : int }

start : num

num : digits base
ER { digits.radix = base.radix;
     num.val      = digits.val; }

digits : digit
ER { digits.val = digit.val; }
       | digits digit
ER { digits[2].radix = digits[1].radix;
     digits[1].val   = digits[2].val * digits[1].radix + digit.val; }

digit : DIGIT
ER { digit.val = int(DIGIT); }

base : "b"
ER { base.radix = 2; }
     | "o"
ER { base.radix = 8; }
     | "d"
ER { base.radix = 10; }

DIGIT : /[0-9]/</code></pre>

<figure><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 388 498" width="388" height="498" role="img" aria-label="Número em base 2 anotado" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="50" y1="424" x2="50" y2="454" style="stroke:#667" stroke-width="1.5"/><line x1="50" y1="354" x2="50" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="148" y1="339" x2="148" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="100" y1="269" x2="50" y2="299" style="stroke:#667" stroke-width="1.5"/><line x1="100" y1="269" x2="148" y2="299" style="stroke:#667" stroke-width="1.5"/><line x1="240" y1="254" x2="240" y2="299" style="stroke:#667" stroke-width="1.5"/><line x1="170" y1="184" x2="100" y2="214" style="stroke:#667" stroke-width="1.5"/><line x1="170" y1="184" x2="240" y2="214" style="stroke:#667" stroke-width="1.5"/><line x1="254" y1="99" x2="170" y2="129" style="stroke:#667" stroke-width="1.5"/><line x1="254" y1="99" x2="338" y2="129" style="stroke:#667" stroke-width="1.5"/><line x1="254" y1="29" x2="254" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="25" y="454" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="50" y="471" text-anchor="middle" xml:space="preserve" style="fill:#667">DIGIT</text><text x="50" y="486" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;1&quot;</text><rect x="11" y="384" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="50" y="401" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">digit</text><text x="19" y="416" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 1</text><rect x="4" y="299" width="93" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="50" y="316" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">digits</text><text x="12" y="331" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 1</text><text x="12" y="346" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ radix = 2</text><rect x="123" y="384" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="148" y="401" text-anchor="middle" xml:space="preserve" style="fill:#667">DIGIT</text><text x="148" y="416" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;0&quot;</text><rect x="109" y="299" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="148" y="316" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">digit</text><text x="117" y="331" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 0</text><rect x="53" y="214" width="93" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="100" y="231" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">digits</text><text x="61" y="246" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 2</text><text x="61" y="261" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ radix = 2</text><rect x="214" y="299" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="240" y="316" text-anchor="middle" xml:space="preserve" style="fill:#667">DIGIT</text><text x="240" y="331" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;1&quot;</text><rect x="200" y="214" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="240" y="231" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">digit</text><text x="208" y="246" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 1</text><rect x="123" y="129" width="93" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="170" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">digits</text><text x="131" y="161" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 5</text><text x="131" y="176" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ radix = 2</text><rect x="291" y="129" width="93" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="338" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">base</text><text x="299" y="161" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ radix = 2</text><rect x="214" y="59" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="254" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">num</text><text x="222" y="91" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 5</text><rect x="228" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="254" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>1 0 1 b = 5. Verde ↑ sintetizado, laranja ↓ herdado. Árvore gerada a partir da execução.</figcaption></figure>

- `SA(x) { a : int }` declara um sintetizado; `IA(x) { a : int }` um herdado.
- Depois de **cada alternativa** vêm as suas regras, em `ER { … }`.
- Se o símbolo se repete, numera-se **a partir de 1 e a contar com o lado esquerdo**: em `digits : digits digit`, `digits[1]` é o pai e `digits[2]` o filho.
- Um terminal é uma string: `int(DIGIT)`, `str(ID)`.
- `CC { condição -> "mensagem"; }` indica o que **tem de ser verdade**.
- Esta gramática **não é L-atribuída**: `digits.radix` depende de `base`, que está à direita.

!!! method "Seis padrões que resolvem quase todas as extensões"
    | Preciso de… | Faço |
    |---|---|
    | contar | base 1; passo `x[1].n = x[2].n + 1` |
    | somar ou fazer a média | dois sintetizados, soma e contagem; divide no fim |
    | máximo ou profundidade | `max(x[2].m, y.m)`; na profundidade, +1 ao entrar |
    | juntar em lista ou dicionário | `x[2].l + [y.v]` ou `x[2].d | { y.k : y.v }` |
    | levar contexto para baixo | herdado copiado: `x[2].c = x[1].c; y.c = x[1].c` |
    | estado que atravessa uma lista | cada elemento herda `before` e sintetiza `after` |

## B8. Grafos de programa {{E}}

| Grafo | Nós | Arestas | Responde a |
|---|---|---|---|
| Fluxo de controlo | blocos básicos | caminhos possíveis | o que é alcançável? onde há ciclos? |
| Fluxo de dados (DFG) | cálculos | quem produz → quem usa | que definições chegam aqui? é constante? |
| Dependências (PDG) | instruções | dados + controlo | o que influencia esta linha? (*slicing*) |

**Bloco básico:** sequência de instruções com uma só entrada e uma só saída. Se a primeira corre, correm todas.

| Dependência | Padrão | Exemplo |
|---|---|---|
| fluxo (verdadeira) | escreve, depois lê | `a = 1; b = a` |
| anti | lê, depois escreve | `b = a; a = 2` |
| saída | escreve, depois escreve | `a = 1; a = 2` |

!!! ex "Definições alcançáveis [NB8]"
        y = 0;                  // B1: y₁
        if (x > 0) y = y + 1;   // B2: y₂
        else       y = y - 1;   // B3: y₃
        while (y < 5)           // B4
            y = y + 2;          // B5: y₄
        return y;               // B6
    | Bloco | Que `y` podem chegar |
    |---|---|
    | B2, B3 | y₁ |
    | B4, B5, B6 | y₂, y₃, y₄ |

    y₁ nunca chega a B4: os dois ramos voltam a escrever em `y`. y₄ chega a B4 e a B5 por causa do ciclo.

!!! conf "“Código morto” tem dois sentidos"
    O NB8 distingue **inalcançável** (nunca corre; vê-se no grafo de fluxo de controlo) de **morto** (corre, mas o valor nunca é usado; vê-se no DFG). A pergunta 1(l) de X2 chama *dead code* aos blocos inalcançáveis. Se a pergunta falar do *control-flow graph*, responde **alcançabilidade**.

**Outras representações [NB8].** *Three-address code*: no máximo um operador por instrução. **SSA**: cada variável é atribuída uma só vez; nas junções, uma função φ escolhe a versão. Uma representação intermédia comum evita um tradutor por cada par linguagem–máquina.

## B9. Análise estática {{E}}

| | Estática | Dinâmica |
|---|---|---|
| Corre o programa? | não | sim |
| Cobre | todos os comportamentos possíveis | só os que foram executados |
| Limite | tem de aproximar | pode falhar caminhos raros |

**Porque é que se aproxima?** Saber exatamente o que um programa faz é, em geral, **indecidível**.

| Sobre-aproximação | Sub-aproximação |
|---|---|
| inclui tudo o que **pode** acontecer, e talvez mais | só inclui coisas que acontecem **mesmo** |
| **sólida** (*sound*): não escapa nenhum erro | **completa** (*complete*): não há falsos alarmes |
| pode dar falsos positivos | pode ter falsos negativos |

Os termos sólida e completa estão aqui do ponto de vista de um **detetor de erros**, como no NB8.

!!! ex "Intervalos: valor absoluto [NB8]"
    Com x ∈ [−3, 4]: `if (x < 0) y = 0 - x; else y = x;`

    - Ramo x < 0: x ∈ [−3, −1], logo y ∈ [1, 3].
    - Ramo x ≥ 0: x ∈ [0, 4], logo y ∈ [0, 4].
    - Junção: [1, 3] ⊔ [0, 4] = **[0, 4]**. Fica provado que y nunca é negativo.

    Contas: [a,b] + [c,d] = [a+c, b+d]; [a,b] − [c,d] = [a−d, b−c]. Em ciclos, o *widening* garante que a análise termina.

**Taint analysis:** marca dados vindos de fora e vê se chegam a um sítio sensível sem serem limpos.

## B10. Qualidade de linguagens e gramáticas {{I}}

| Fator [NB7] | Pergunta que o resume |
|---|---|
| Expressividade | Digo o que quero com clareza? |
| Documentação | Consigo explicar o código dentro do código? |
| Unicidade | Há uma só maneira de dizer cada coisa? |
| Consistência | Problemas parecidos resolvem-se de forma parecida? |
| Extensibilidade | Posso acrescentar conceitos à linguagem? |
| Escalabilidade | Serve para programas pequenos e grandes? |
| Fiabilidade | Ajuda a evitar erros (tipos, limites, exceções)? |
| Modularidade | Posso dividir em partes independentes? |

!!! warn "Consistência não é unicidade"
    As duas perguntas que saíram tinham a mesma resposta: **consistência**. X1: resolver problemas análogos com estratégias semelhantes. X2: acrescentar coisas novas e manter as antigas por compatibilidade.

| Métricas de gramáticas | Exemplos |
|---|---|
| Tamanho | nº de terminais, não terminais e produções; comprimento do lado direito; tamanho da tabela |
| Forma | recursão (esquerda, direita, direta), notação (BNF ou EBNF) |
| Lexicográficas | clareza dos nomes e palavras-chave, comentários |

## B11. Ferramentas e IDE {{C}}

- **LSP** [NB9]: protocolo entre editor e servidor de linguagem. Um servidor serve vários editores. Usa JSON-RPC.
- **Pedido** (tem `id` e espera resposta): *hover*, *definition*, *rename*, *completion*. **Notificação** (sem resposta): `didOpen`, `didChange`, `publishDiagnostics`.
- **Posições:** o Lark conta linhas e colunas a partir de 1; o LSP a partir de **0**, com o fim exclusivo. Linha 3, coluna 5 no Lark → linha 2, carácter 4 no LSP.
- **DAP:** o equivalente para depuração. **MCP:** ferramentas, recursos e *prompts* para agentes.

# C. Exercícios práticos e metodologia

## C1. Método da pergunta 2 {{E}}

!!! method "Alínea a alínea"
    1. **a)** Tabela com atributo, tipo e o que guarda. Justifica: sobe dos filhos, ou desce do pai e dos irmãos.
    2. **b)** Escreve as dependências com setas e põe por ordem. Fórmula frequente: tokens → herdados a descer → sintetizados a subir.
    3. **c)** Desenha a árvore **sem** atributos. Preenche os herdados de cima para baixo e só depois os sintetizados de baixo para cima. Com recursão à esquerda, o primeiro elemento fica no fundo; com recursão à direita, fica o último.
    4. **d)** Declara o atributo, caso base, passo recursivo, e propaga até ao símbolo pedido.
    5. **e)** `CC` na produção onde o valor existe. A condição é **positiva**.

!!! warn "Erros que custam pontos"
    - Trocar `x[1]` e `x[2]`.
    - Esquecer `int(…)` e somar strings.
    - Esquecer de passar o herdado ao elemento **e** ao resto da lista.
    - Escrever na CC a condição de erro em vez da condição certa.
    - Esquecer a segunda alternativa da regra.

### Caso resolvido: encomendas com IVA {{COMP}}

Cenário inventado por mim, no formato do teste. Tenta cada alínea antes de abrir.

<div class="enun"><p>Consider the following AG for a list of orders, each with its VAT rate:</p><pre><code>SA(orders) { totals : list }
SA(order)  { total : float }
SA(lines)  { total : float }
IA(lines)  { vat : int }
SA(line)   { total : float }
IA(line)   { vat : int }
SA(qty)    { val : int }
SA(price)  { val : int }

start : orders

orders : order
ER { orders.totals = [order.total]; }
       | orders ";" order
ER { orders[1].totals = orders[2].totals + [order.total]; }

order : "vat" INT ":" lines
ER { lines.vat   = int(INT);
     order.total = lines.total; }

lines : line
ER { line.vat    = lines.vat;
     lines.total = line.total; }
      | lines "," line
ER { lines[2].vat   = lines[1].vat;
     line.vat       = lines[1].vat;
     lines[1].total = lines[2].total + line.total; }

line : ID qty "x" price
ER { line.total = qty.val * price.val * (100 + line.vat) / 100; }

qty : INT
ER { qty.val = int(INT); }

price : INT
ER { price.val = int(INT); }

ID  : /[a-z]+/
INT : /[0-9]+/</code></pre><p>Input for (c): <code>vat 23 : book 2 x 10, pen 5 x 1</code></p></div>

**a)** Identify the inherited and synthesized attributes in the AG above, and explain the information they contain.

<details class="sol long"><summary>a)</summary><ul><li><b>Herdado:</b> <code>vat</code>, em <code>lines</code> e <code>line</code>: a taxa de IVA da encomenda.</li><li><b>Sintetizados:</b> <code>qty.val</code> e <code>price.val</code> (números lidos dos tokens), <code>line.total</code> (preço da linha com IVA), <code>lines.total</code> e <code>order.total</code> (somas) e <code>orders.totals</code> (lista com o total de cada encomenda).</li></ul></details>

**b)** What is a valid evaluation order for the declared attributes?

<details class="sol long"><summary>b)</summary><p><code>lines.vat</code> → <code>line.vat</code> (a descer) → <code>qty.val</code>, <code>price.val</code> → <code>line.total</code> → <code>lines.total</code> → <code>order.total</code> → <code>orders.totals</code> (a subir). <code>qty.val</code> e <code>price.val</code> só dependem de tokens e podem vir primeiro.</p></details>

**c)** Draw the abstract syntax tree (AST) with the annotated attributes for the given input.

<details class="sol long"><summary>c)</summary><figure><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 556 568" width="556" height="568" role="img" aria-label="Encomenda anotada" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="170" y1="494" x2="170" y2="524" style="stroke:#667" stroke-width="1.5"/><line x1="264" y1="494" x2="264" y2="524" style="stroke:#667" stroke-width="1.5"/><line x1="176" y1="424" x2="89" y2="454" style="stroke:#667" stroke-width="1.5"/><line x1="176" y1="424" x2="170" y2="454" style="stroke:#667" stroke-width="1.5"/><line x1="176" y1="424" x2="264" y2="454" style="stroke:#667" stroke-width="1.5"/><line x1="176" y1="339" x2="176" y2="369" style="stroke:#667" stroke-width="1.5"/><line x1="422" y1="409" x2="422" y2="454" style="stroke:#667" stroke-width="1.5"/><line x1="512" y1="409" x2="512" y2="454" style="stroke:#667" stroke-width="1.5"/><line x1="428" y1="339" x2="344" y2="369" style="stroke:#667" stroke-width="1.5"/><line x1="428" y1="339" x2="422" y2="369" style="stroke:#667" stroke-width="1.5"/><line x1="428" y1="339" x2="512" y2="369" style="stroke:#667" stroke-width="1.5"/><line x1="302" y1="254" x2="176" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="302" y1="254" x2="428" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="164" y1="169" x2="26" y2="199" style="stroke:#667" stroke-width="1.5"/><line x1="164" y1="169" x2="302" y2="199" style="stroke:#667" stroke-width="1.5"/><line x1="164" y1="99" x2="164" y2="129" style="stroke:#667" stroke-width="1.5"/><line x1="164" y1="29" x2="164" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="4" y="199" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="26" y="216" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="26" y="231" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;23&quot;</text><rect x="60" y="454" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="89" y="471" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="89" y="486" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;book&quot;</text><rect x="151" y="524" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="170" y="541" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="170" y="556" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2&quot;</text><rect x="130" y="454" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="170" y="471" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">qty</text><text x="138" y="486" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 2</text><rect x="242" y="524" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="264" y="541" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="264" y="556" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;10&quot;</text><rect x="221" y="454" width="86" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="264" y="471" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">price</text><text x="229" y="486" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 10</text><rect x="120" y="369" width="114" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="176" y="386" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">line</text><text x="128" y="401" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ total = 24.6</text><text x="128" y="416" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ vat = 23</text><rect x="120" y="284" width="114" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="176" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">lines</text><text x="128" y="316" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ total = 24.6</text><text x="128" y="331" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ vat = 23</text><rect x="319" y="369" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="344" y="386" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="344" y="401" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;pen&quot;</text><rect x="403" y="454" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="422" y="471" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="422" y="486" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;5&quot;</text><rect x="382" y="369" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="422" y="386" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">qty</text><text x="390" y="401" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 5</text><rect x="494" y="454" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="512" y="471" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="512" y="486" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;1&quot;</text><rect x="473" y="369" width="79" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="512" y="386" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">price</text><text x="481" y="401" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ val = 1</text><rect x="372" y="284" width="114" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="428" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">line</text><text x="380" y="316" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ total = 6.15</text><text x="380" y="331" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ vat = 23</text><rect x="242" y="199" width="121" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="302" y="216" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">lines</text><text x="250" y="231" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ total = 30.75</text><text x="250" y="246" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ vat = 23</text><rect x="104" y="129" width="121" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="164" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">order</text><text x="112" y="161" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ total = 30.75</text><rect x="93" y="59" width="142" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="164" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">orders</text><text x="101" y="91" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ totals = [30.75]</text><rect x="139" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="164" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>Verde ↑ = sintetizado, laranja ↓ = herdado.</figcaption></figure><p>2 × 10 × 1,23 = 24,6; 5 × 1 × 1,23 = 6,15; total 30,75.</p></details>

**d)** Extend the AG to calculate, for each order, the value of its most expensive line.

<details class="sol long"><summary>d)</summary><pre><code>SA(order) { best : float }
SA(lines) { best : float }

order : "vat" INT ":" lines
ER { order.best = lines.best; }

lines : line
ER { lines.best = line.total; }
      | lines "," line
ER { lines[1].best = max(lines[2].best, line.total); }</code></pre><p>Com a entrada dada: 24,6.</p></details>

**e)** Add a context condition to check that all quantities are positive.

<details class="sol long"><summary>e)</summary><pre><code>line : ID qty "x" price
CC { qty.val &gt; 0 -&gt; "The quantity must be positive"; }</code></pre><p>A gramática já exclui negativos (<code>INT</code> não tem sinal); falta excluir o zero.</p></details>

## C2. Método da pergunta 3 {{E}}

!!! method "Alínea a alínea"
    1. **a)** Uma regra por conceito do enunciado. Define todos os terminais e acaba com `%ignore WS`. Escreve as assunções que fizeres.
    2. **b)** Cada nó tem o nome da regra; as folhas são os tokens com nome. Sem chavetas nem palavras-chave.
    3. **Calcular** → Transformer. Escreve um método por regra, das folhas para cima. Diz em comentário o que cada um devolve.
    4. **Validar** → Interpreter. No `__init__`, o que já foi visto e a lista de erros. Um método por regra que declara e outro por regra que usa.

### Caso resolvido: contas e transferências {{COMP}}

<div class="enun"><p>Consider a DSL for bank accounts and transfers:</p><pre>accounts { alice : 100; bob : 50; }
transfers { alice -> bob : 30; bob -> alice : 70; }</pre></div>

**a)** Write a context-free grammar (CFG) to recognize this language.

<details class="sol long"><summary>a)</summary><pre><code>start: accounts transfers
accounts: "accounts" "{" account+ "}"
account: ID ":" INT ";"
transfers: "transfers" "{" transfer* "}"
transfer: ID "-&gt;" ID ":" INT ";"

ID: /[a-z]\w*/
%import common.INT
%import common.WS
%ignore WS</code></pre></details>

**b)** Draw the abstract syntax tree (AST) resulting from processing the example under your CFG.

<details class="sol long"><summary>b)</summary><figure><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 647 213" width="647" height="213" role="img" aria-label="AST do exemplo" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="72" y1="139" x2="36" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="72" y1="139" x2="106" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="199" y1="139" x2="170" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="199" y1="139" x2="229" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="135" y1="84" x2="72" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="135" y1="84" x2="199" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="360" y1="139" x2="296" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="360" y1="139" x2="366" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="360" y1="139" x2="425" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="553" y1="139" x2="484" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="553" y1="139" x2="554" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="553" y1="139" x2="621" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="456" y1="84" x2="360" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="456" y1="84" x2="553" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="296" y1="29" x2="135" y2="59" style="stroke:#667" stroke-width="1.5"/><line x1="296" y1="29" x2="456" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="4" y="169" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="36" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="36" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;alice&quot;</text><rect x="81" y="169" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="106" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="106" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;100&quot;</text><rect x="39" y="114" width="65" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="72" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">account</text><rect x="144" y="169" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="170" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="170" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;bob&quot;</text><rect x="207" y="169" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="229" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="229" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;50&quot;</text><rect x="167" y="114" width="65" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="199" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">account</text><rect x="99" y="59" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="135" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">accounts</text><rect x="263" y="169" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="296" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="296" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;alice&quot;</text><rect x="340" y="169" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="366" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="366" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;bob&quot;</text><rect x="403" y="169" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="425" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="425" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;30&quot;</text><rect x="324" y="114" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="360" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">transfer</text><rect x="459" y="169" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="484" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="484" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;bob&quot;</text><rect x="522" y="169" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="554" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="554" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;alice&quot;</text><rect x="599" y="169" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="621" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="621" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;70&quot;</text><rect x="517" y="114" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="553" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">transfer</text><rect x="417" y="59" width="79" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="456" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">transfers</text><rect x="270" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="296" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>Árvore gerada pelo Lark.</figcaption></figure></details>

**c)** Write an AST transformation that returns a dictionary with the final balance of each account.

<details class="sol long"><summary>c)</summary><pre><code>from lark import Transformer

class Balances(Transformer):
    ID = str
    INT = int

    def account(self, children):
        return tuple(children)             # (nome, saldo)

    def accounts(self, pairs):
        return dict(pairs)

    def transfer(self, children):
        return tuple(children)             # (origem, destino, valor)

    def transfers(self, ts):
        return ts

    def start(self, children):
        balance, transfers = children
        for src, dst, amount in transfers:
            balance[src] -= amount
            balance[dst] += amount
        return balance</code></pre><p>No exemplo: alice 140, bob 10.</p></details>

**d)** Validate whether: all the accounts in transfers exist; no account is declared twice; no transfer exceeds the balance available at that moment.

<details class="sol long"><summary>d)</summary><pre><code>from lark.visitors import Interpreter

class BankValidator(Interpreter):
    def __init__(self):
        self.balance = {}
        self.errors = []

    def account(self, tree):
        name, value = str(tree.children[0]), int(tree.children[1])
        if name in self.balance:
            self.errors.append(f"{name}: declared twice")
        self.balance[name] = value

    def transfer(self, tree):
        src, dst = str(tree.children[0]), str(tree.children[1])
        amount = int(tree.children[2])
        unknown = [a for a in (src, dst) if a not in self.balance]
        if unknown:
            self.errors += [f"{a}: unknown account" for a in unknown]
        elif amount &gt; self.balance[src]:
            self.errors.append(f"{src}: only has {self.balance[src]}, cannot send {amount}")
        else:
            self.balance[src] -= amount
            self.balance[dst] += amount</code></pre><p>“At that moment” obriga a <b>ir atualizando</b> os saldos durante a visita: não basta comparar com o saldo inicial.</p></details>

## C3. Mais casos para treinar

Estão no [Arcade](EG%20Arcade.html#casos), com pontos-chave para te corrigires:

- **Listas mistas com média**: Exercício oficial EX04, exercício 1 (resolução minha, verificada com os testes do notebook)
- **Listas encaixadas com numeração**: Adaptado do exercício oficial EX04, exercício 3
- **Números em várias bases**: Cenário de treino (exemplo clássico, adaptado ao LarkAG)
- **Lógica de primeira ordem**: Exercício oficial EX04, exercício 2 (resolução minha, verificada com os testes do notebook). Mais difícil do que o teste
- **Autómatos finitos**: Cenário de treino (criado por mim, no formato do teste)
- **Pastas e ficheiros (recursivo)**: Cenário de treino (criado por mim, no formato do teste)

# D. Análise das provas anteriores

## D1. Estrutura {{EXP}}

| Prova | Pergunta 1 (8 v) | Pergunta 2 (5 v) | Pergunta 3 (7 v) |
|---|---|---|---|
| X1, modelo | 16 escolhas múltiplas | Famílias: apelido herdado; contar filhos; mínimo de 2 filhos | Horários: Transformer para dicionário (2); validação (2,5) |
| X2, época normal | 16 escolhas múltiplas | Disciplinas e notas: média de cada aluno em cada disciplina; condição sobre o número de notas | Labirinto em grelha: validação (2); pontos do percurso (2,5) |

## D2. Temas da pergunta 1 {{PAD}}

| Tema | X1 | X2 |
|---|---|---|
| SDT e AST | 5 | 4 |
| Gramáticas de atributos | 2 | 3 |
| Grafos de programa | 2 | 2 |
| Análise estática | 2 | 2 |
| Pipeline e linguagens | 2 | 1 |
| Linguagens regulares | 1 | 2 |
| Gramáticas e PDA | 1 | 1 |
| Qualidade | 1 | 1 |
| Parsing LL e LR; ferramentas | 0 | 0 |

## D3. O que se repete {{PAD}}

- A pergunta 2 tem sempre **uma lista recursiva** com um atributo herdado que a percorre. Vê o lado da recursão: em X1 (`nomes`) é à esquerda, em X2 (`students`) é à **direita**, e a árvore cai para o outro lado.
- A alínea d) pediu um atributo novo que **conta** (X1) e outro que **faz médias** (X2). A alínea e) pediu sempre uma **condição de contexto**.
- A pergunta 3 pede sempre um cálculo **e** uma validação com várias condições.
- Na escolha múltipla, as opções erradas descrevem muitas vezes o conceito vizinho ou exageram (*cannot*, *always*, *only*). É só uma pista: algumas respostas certas também têm *all*, *every* ou *only*.

!!! inf "O que é provável em janeiro de 2027 (hipóteses, não certezas)"
    - O mesmo formato, com outros dois cenários {{INF}}.
    - Na pergunta 1, o peso continua em SDT/AST, gramáticas de atributos, grafos e análise estática {{INF}}.
    - Pode aparecer uma pergunta sobre ferramentas e LSP: o NB9 faz parte dos notebooks de 2026/27 e nunca saiu {{INF}}.

# E. Preparação ativa

!!! obj "Como usar"
    Perguntas **reais**, em inglês como na prova. Responde em papel e só depois consulta E5 e E6. Não há chave oficial: as respostas são minhas e têm a justificação.

## E1. Pergunta 1 do teste modelo (X1)

<div class="mcq"><b>1a)</b> What distinguishes computer languages from natural languages?<ol type="A"><li>Computer languages allow ambiguous semantics but strict syntax.</li><li>Computers always extract exact meaning from natural languages.</li><li>Computer languages have strict syntax and unambiguous semantics.</li><li>Natural languages have stricter syntax rules than computer languages.</li></ol></div>

<div class="mcq"><b>1b)</b> What is a formal language?<ol type="A"><li>A language with ambiguous syntax used for natural communication.</li><li>A set of words built from an alphabet, defined mathematically.</li><li>A programming language with strict type checking.</li><li>Any language that can be executed by a computer.</li></ol></div>

<div class="mcq"><b>1c)</b> Which of the following formalisms is strictly more expressive than finite automata?<ol type="A"><li>Deterministic finite automata (DFAs).</li><li>Pushdown automata (PDAs).</li><li>Regular expressions (REs).</li><li>Non-deterministic finite automata (NFAs).</li></ol></div>

<div class="mcq"><b>1d)</b> What makes a context-free grammar (CFG) ambiguous?<ol type="A"><li>Having more than one start symbol.</li><li>The language it recognizes is finite.</li><li>Allowing multiple syntax trees or leftmost/rightmost derivations for the same word.</li><li>The presence of ε-productions.</li></ol></div>

<div class="mcq"><b>1e)</b> What is the primary characteristic of syntax-directed translation (SDT)?<ol type="A"><li>Semantic analysis is performed only after the AST is fully constructed.</li><li>All attributes must be inherited attributes.</li><li>Semantic actions are executed during parsing as grammar rules are recognized.</li><li>Parsing and semantics are strictly separated into independent modules.</li></ol></div>

<div class="mcq"><b>1f)</b> In bottom-up parsing, when are semantic actions typically executed in SDT?<ol type="A"><li>When the parser performs a reduction using a grammar rule.</li><li>Before the parser reads any input tokens.</li><li>Only after the final parse tree is built.</li><li>Whenever a shift operation occurs.</li></ol></div>

<div class="mcq"><b>1g)</b> Which is a core difference between SDT and AST-based translation?<ol type="A"><li>SDT translation separates parsing from semantic analysis.</li><li>AST-based translation separates parsing from semantic analysis.</li><li>SDT requires an AST to be built previously.</li><li>AST-based translation cannot support inherited attributes.</li></ol></div>

<div class="mcq"><b>1h)</b> Which of these tasks is most appropriate for a Transformer rather than a Visitor?<ol type="A"><li>Performing type checking.</li><li>Executing a program with conditionals and loops.</li><li>Evaluating arithmetic expressions into a numeric result.</li><li>Mutating tokens in-place.</li></ol></div>

<div class="mcq"><b>1i)</b> Which statement best describes an attribute grammar (AG)?<ol type="A"><li>A grammar that replaces ASTs entirely.</li><li>A grammar annotated with synthesized attributes.</li><li>A grammar used only for code generation.</li><li>A grammar extended with attributes and semantic rules.</li></ol></div>

<div class="mcq"><b>1j)</b> In attribute grammars (AGs), semantic rules:<ol type="A"><li>Define how attribute values are computed for each production.</li><li>Are executed in arbitrary order.</li><li>Specify how terminals should be printed.</li><li>Eliminate the need for parsing.</li></ol></div>

<div class="mcq"><b>1k)</b> Which challenge often arises when implementing inherited attributes in SDT?<ol type="A"><li>They may require semantic actions to execute before all children are parsed.</li><li>They result in ambiguous grammars.</li><li>Inherited attributes cannot have complex datatypes.</li><li>There is no challenge for inherited attributes, SDT acts top-down.</li></ol></div>

<div class="mcq"><b>1l)</b> Which statement best describes the role of a Control-Flow Graph (CFG)?<ol type="A"><li>It ensures variables are only assigned once through a transformation.</li><li>It models all possible execution paths through a program by connecting basic blocks.</li><li>It tracks the flow of data values between definitions and uses.</li><li>It represents the syntactic structure of a program, similar to an AST.</li></ol></div>

<div class="mcq"><b>1m)</b> Reaching definitions analysis is used in data-flow analysis to:<ol type="A"><li>Find which definitions can reach a use at runtime.</li><li>Determine if a value is constant across all paths.</li><li>Detect unreachable blocks in a procedure.</li><li>Identify which control-flow edges correspond to loops.</li></ol></div>

<div class="mcq"><b>1n)</b> What is the primary goal of static program analysis?<ol type="A"><li>To improve runtime performance through caching.</li><li>To learn about all possible program behaviors without running it.</li><li>To observe actual executions of a program.</li><li>To execute the program on symbolic inputs.</li></ol></div>

<div class="mcq"><b>1o)</b> Which of the following is a key limitation of dynamic analysis?<ol type="A"><li>It may miss rare execution paths not tested.</li><li>It cannot observe concrete program behaviors.</li><li>It always requires full code coverage.</li><li>It cannot handle external inputs.</li></ol></div>

<div class="mcq"><b>1p)</b> Which quality factor focuses on the ability to solve analogous problems using similar strategies and constructs?<ol type="A"><li>Expressiveness</li><li>Reliability</li><li>Consistency</li><li>Uniqueness</li></ol></div>

## E2. Pergunta 1 do teste 2025/26 (X2)

<div class="mcq"><b>1a)</b> What is the primary goal of semantic elaboration in the language processing pipeline?<ol type="A"><li>To generate the final output code or interpretation results.</li><li>To convert characters into tokens for later stages.</li><li>To annotate the AST with information such as types, scopes, and bindings.</li><li>To restructure the input according to grammar rules.</li></ol></div>

<div class="mcq"><b>1b)</b> Which statement about regular languages (RLs) is correct?<ol type="A"><li>They can only be recognized using deterministic finite automata.</li><li>They can be recognized using finite automata or regular expressions.</li><li>They require a stack to be recognized.</li><li>They are more expressive than context-free languages.</li></ol></div>

<div class="mcq"><b>1c)</b> Which of the following statements is true regarding regular expressions (REs) and finite automata (FAs)?<ol type="A"><li>Every RE can be converted into an equivalent FA and vice versa.</li><li>REs cannot describe empty strings.</li><li>FAs can recognize languages that REs cannot.</li><li>REs are more expressive than context-free grammars (CFGs).</li></ol></div>

<div class="mcq"><b>1d)</b> Which of the following is a characteristic of a context-free grammar (CFG)?<ol type="A"><li>It can only generate regular languages.</li><li>Each production has a single non-terminal symbol on the left-hand side.</li><li>Each production has exactly one terminal symbol on the left-hand side.</li><li>It cannot contain recursive productions.</li></ol></div>

<div class="mcq"><b>1e)</b> Which challenge is associated with syntax-directed translation (SDT)?<ol type="A"><li>It cannot compute synthesized attributes.</li><li>It cannot detect semantic errors.</li><li>It tightly couples semantic actions to the grammar, making maintenance difficult.</li><li>It requires multiple AST traversals for every computation.</li></ol></div>

<div class="mcq"><b>1f)</b> Why can syntax-directed translation (SDT) be efficient compared to AST-based approaches?<ol type="A"><li>Semantic actions are executed during parsing, avoiding a second semantic pass.</li><li>It guarantees that no semantic errors will occur after parsing.</li><li>It automatically optimizes attribute dependencies.</li><li>It eliminates parsing entirely.</li></ol></div>

<div class="mcq"><b>1g)</b> Which of the following best describes an abstract syntax tree (AST)?<ol type="A"><li>A complete and detailed representation of all syntactic tokens and grammar symbols.</li><li>A structure produced only after code generation.</li><li>A tree that preserves only semantically relevant structure, removing syntactic noise.</li><li>A non-hierarchical list of tokens annotated with semantic attributes.</li></ol></div>

<div class="mcq"><b>1h)</b> Why are modern compilers more likely to use AST-based semantic elaboration instead of syntax-directed translation (SDT)?<ol type="A"><li>SDT is incompatible with recursive grammars.</li><li>AST-based elaboration is faster than SDT in all cases.</li><li>SDT cannot handle synthesized attributes.</li><li>AST-based elaboration is more modular, separates parsing from semantic analysis.</li></ol></div>

<div class="mcq"><b>1i)</b> What is the primary goal of an attribute grammar (AG)?<ol type="A"><li>To enforce lexical scoping rules during parsing.</li><li>To replace context-free grammars entirely.</li><li>To provide a declarative mechanism to attach semantic information to syntactic constructs.</li><li>To optimize code during compilation.</li></ol></div>

<div class="mcq"><b>1j)</b> Which statement best distinguishes synthesized attributes?<ol type="A"><li>They are computed from the attributes of the node’s children.</li><li>They cannot participate in attribute dependencies.</li><li>They flow from the parent node down to children.</li><li>They can only hold Boolean values.</li></ol></div>

<div class="mcq"><b>1k)</b> How is the order of attribute evaluation determined in an attribute grammar (AG)?<ol type="A"><li>It always follows a strict left-to-right traversal of the parse tree.</li><li>It is fixed by the sequence in which productions appear in the grammar.</li><li>It is derived from the dependency graph of attributes.</li><li>It is predetermined by the parser type (LL or LR).</li></ol></div>

<div class="mcq"><b>1l)</b> Dead code detection using a control-flow graph (CFG) is based on:<ol type="A"><li>Checking for blocks that cannot appear in any loop.</li><li>Determining which blocks are not reachable from the entry block.</li><li>Identifying nodes that have no outgoing data-flow edges.</li><li>Finding definitions that never reach any use.</li></ol></div>

<div class="mcq"><b>1m)</b> Data-flow graphs (DFGs) primarily capture:<ol type="A"><li>Control dependencies between branches and statements.</li><li>Memory layout of variables at runtime.</li><li>Value production and consumption relationships between operations.</li><li>The call structure between different functions.</li></ol></div>

<div class="mcq"><b>1n)</b> Why must static analyses use approximations?<ol type="A"><li>Approximations are easier to implement.</li><li>Static analysis techniques are not intended to be precise.</li><li>Exact reasoning about program behavior is generally undecidable.</li><li>Programming languages forbid exact reasoning.</li></ol></div>

<div class="mcq"><b>1o)</b> What is the main characteristic of an over-approximate analysis?<ol type="A"><li>It includes all behaviors that may occur.</li><li>It considers only behaviors that are proven to occur.</li><li>It reports no false positives.</li><li>It is incomplete but precise.</li></ol></div>

<div class="mcq"><b>1p)</b> A language that adds new features but keeps legacy constructs for compatibility risks reducing which quality factor?<ol type="A"><li>Reliability</li><li>Consistency</li><li>Scalability</li><li>Modularity</li></ol></div>

## E3. Perguntas 2 e 3 do teste modelo (X1)

### Pergunta 2 · Famílias: pais, mães e filhos

<div class="enun"><p>Consider the following attribute grammar (AG), presented in the LarkAG syntax:</p><pre><code>SA(familia)       { pares : list }
SA(apelido)       { txt : str }
SA(filhos)        { pares : list }
SA(nomes)         { pares : list }
IA(nomes)         { apel : str }

start : familias
familias : familia
         | familias ";" familia

familia : pai "+" mae ":" filhos
ER { familia.pares = filhos.pares; }

pai : NOME
mae : NOME

filhos : nomes "-" apelido
ER { nomes.apel   = apelido.txt;
     filhos.pares = nomes.pares; }

nomes : NOME
ER { nomes.pares = [(str(NOME), nomes.apel)]; }
      | nomes "," NOME
ER { nomes[1].pares = nomes[2].pares + [(str(NOME), nomes[1].apel)];
     nomes[2].apel  = nomes[1].apel; }

apelido : NOME
ER { apelido.txt = str(NOME); }

NOME : /[a-zA-Z]+/</code></pre><p>Input for (c):</p><pre>manuel + ana : Rosa, Rui, Helena - henriques;
jose + joana : teresa - sousa</pre><ul class="al"><li><b>a)</b> Identify the inherited and synthesized attributes in the AG above, and explain the information they contain. <i>(0,7 v)</i></li><li><b>b)</b> What is a valid evaluation order for the declared attributes? <i>(0,7 v)</i></li><li><b>c)</b> Draw the abstract syntax tree (AST) with the annotated attributes, resulting from processing the text with the given AG. <i>(1,5 v)</i></li><li><b>d)</b> Extend the AG with the attributes, and the corresponding evaluation rules, needed to calculate the number of children per family. <i>(1,5 v)</i></li><li><b>e)</b> Add a context condition to the AG to check whether all families have at least 2 children. <i>(0,6 v)</i></li></ul></div>

### Pergunta 3 · Horários de empregados

<div class="enun"><p>Consider that a software company has a schedule management system for employees, which supports both employees preferences and schedule restrictions. The system supports the definition of schedules in a domain-specific language. Example of the expected syntax:</p>
<pre>employees {
    employee alice: "Alice Johnson" preferences {
        availability: 2025-03-21, 2025-03-22, 2025-03-23;
        preferredShift: morning;
    }
    employee bob: "Bob Smith" preferences {
        availability: 2025-03-24, 2025-03-25;
        preferredShift: evening;
} }
schedule {
    assign alice to morning on 2025-03-21;
    assign bob to evening on 2025-03-24;
}</pre><ul class="al"><li><b>a)</b> Write a context-free grammar (CFG) to recognize this language. <i>(2 v)</i></li><li><b>b)</b> Draw the abstract syntax tree (AST) resulting from processing the example under your CFG. <i>(0,5 v)</i></li><li><b>c)</b> Write an AST transformation (using, for instance, a Lark Transformer) to retrieve a dictionary from employee names to their availability. <i>(2 v)</i></li><li><b>d)</b> Validate (using, for instance, a Lark Visitor) whether a schedule specification is valid: all assigned employees exist in the list of employees; the assigned schedules are consistent with the availability and preferred shift. <i>(2,5 v)</i></li></ul></div>

## E4. Perguntas 2 e 3 do teste 2025/26 (X2)

### Pergunta 2 · Disciplinas e notas

<div class="enun"><p>Consider the following attribute grammar (AG), presented in the LarkAG syntax, to store the student grades in a list of courses:</p><pre><code>SA(courses)  { enrolled : dict }
SA(course)   { name : str, enrolled : list }
SA(students) { enrolled : list }
IA(students) { assigns : int }
SA(student)  { name : str }
IA(student)  { assigns : int }

start : courses

courses : courses ";" course
ER { courses[1].enrolled = courses[2].enrolled | { course.name : course.enrolled }; }
        | course
ER { courses.enrolled = { course.name : course.enrolled }; }

course : ID "," INT ":" students
ER { course.name = str(ID);
     course.enrolled = students.enrolled;
     students.assigns = int(INT); }

students : student
ER { student.assigns = students.assigns;
     students.enrolled = [student.name]; }
         | student "," students
ER { student.assigns = students[1].assigns;
     students[2].assigns = students[1].assigns;
     students[1].enrolled = [student.name] + students[2].enrolled; }

student : "(" ID "," grades ")"
ER { student.name = str(ID); }

grades : INT
       | grades "," INT

ID : /[a-zA-Z]+/
INT : /\d+/</code></pre><p>Input for (c):</p><pre>EG , 2 : (John, 10, 12), (Jane, 18, 17);
MF , 3 : (John, 7, 12, 20), (Jane, 37, 13, 17)</pre><ul class="al"><li><b>a)</b> Identify the inherited and synthesized attributes in the AG above, and explain the information they contain. <i>(0,7 v)</i></li><li><b>b)</b> What is a valid evaluation order for the declared attributes? <i>(0,7 v)</i></li><li><b>c)</b> Draw the abstract syntax tree (AST) with the annotated attributes, resulting from processing the text with the given AG. <i>(1,5 v)</i></li><li><b>d)</b> Extend the AG with the attributes, and the corresponding evaluation rules, needed to calculate the average grade of each student in each course. <i>(1,5 v)</i></li><li><b>e)</b> Add a context condition to the AG to check whether students have the correct number of grades assigned. <i>(0,6 v)</i></li></ul></div>

### Pergunta 3 · Labirinto em grelha

<div class="enun"><p>Consider that you are encoding a grid labyrinth, which has a size, a starting position for the player, a list of penalty and bonus positions, and a list of instructions that are specified to move the player.</p>
<pre>size : 10 x 10;
start : 5 5;
penalty : 2 3, 5 4, 2 6;
bonus : 1 3, 6 6, 4 4, 7 6, 6 4;
instructions : U L R R;</pre><ul class="al"><li><b>a)</b> Write a context-free grammar (CFG) to recognize this language. <i>(2 v)</i></li><li><b>b)</b> Draw the abstract syntax tree (AST) resulting from processing the example under your CFG. <i>(0,5 v)</i></li><li><b>c)</b> Validate (using, for instance, a Lark Visitor or Interpreter) whether a grid declaration is valid: the start, penalty and bonus positions are within the size of the grid; they must not overlap with each other. <i>(2 v)</i></li><li><b>d)</b> Write an AST transformation (using, for instance, a Lark Transformer) to retrieve the points obtained from following the instructions. Each bonus position gives 1 point, and each penalty position takes 1 point. You can assume the instructions do not move outside the grid. <i>(2,5 v)</i></li></ul></div>

## E5. Soluções da pergunta 1

<details class="sol long"><summary>Teste modelo (X1)</summary><h4>Teste modelo (X1)</h4><table><tr><th></th><th>Resposta</th><th>Porquê</th></tr><tr><td>a</td><td><b>C.</b> Computer languages have strict syntax and unambiguous semantics.</td><td>Uma linguagem de computador é definida de forma precisa: sintaxe rígida e um só significado. É isso que permite processá-la automaticamente [NB01].</td></tr><tr><td>b</td><td><b>B.</b> A set of words built from an alphabet, defined mathematically.</td><td>Linguagem formal = conjunto de palavras sobre um alfabeto (L ⊆ Σ*). Nem todas se executam: HTML e JSON também são linguagens formais [NB01–02].</td></tr><tr><td>c</td><td><b>B.</b> Pushdown automata (PDAs).</td><td>DFA, NFA e RE têm todos o mesmo poder (linguagens regulares). O PDA acrescenta uma pilha e reconhece linguagens independentes do contexto, como aⁿbⁿ [NB02, NB04].</td></tr><tr><td>d</td><td><b>C.</b> Allowing multiple syntax trees or leftmost/rightmost derivations for the same word.</td><td>Ambígua = alguma palavra tem duas ou mais árvores sintáticas (ou, o que é equivalente, duas derivações mais à esquerda) [NB04].</td></tr><tr><td>e</td><td><b>C.</b> Semantic actions are executed during parsing as grammar rules are recognized.</td><td>Na SDT as ações semânticas estão coladas às produções e correm durante o parsing. As opções A e D descrevem a abordagem baseada em AST [NB06].</td></tr><tr><td>f</td><td><b>A.</b> When the parser performs a reduction using a grammar rule.</td><td>Num parser LR, a ação de uma regra corre quando o lado direito é reduzido: nesse momento os valores dos filhos já são conhecidos [NB05–06].</td></tr><tr><td>g</td><td><b>B.</b> AST-based translation separates parsing from semantic analysis.</td><td>Com AST: primeiro constrói-se a árvore, depois percorre-se. A SDT mistura as duas coisas. E a travessia da AST suporta bem herdados (top-down) [NB06].</td></tr><tr><td>h</td><td><b>C.</b> Evaluating arithmetic expressions into a numeric result.</td><td>O Transformer vai de baixo para cima e troca cada nó pelo valor calculado: ideal para reduzir uma expressão a um número. Ciclos e condicionais precisam de controlar a visita (Interpreter). Nota: o NB06 também faz type checking com um Transformer, mas a opção que melhor o define é a C.</td></tr><tr><td>i</td><td><b>D.</b> A grammar extended with attributes and semantic rules.</td><td>AG = CFG + atributos + regras de avaliação. A opção B é incompleta: também há herdados [NB06.4].</td></tr><tr><td>j</td><td><b>A.</b> Define how attribute values are computed for each production.</td><td>Cada produção tem equações que definem os valores dos atributos. A ordem não é arbitrária: respeita as dependências [NB06.4].</td></tr><tr><td>k</td><td><b>A.</b> They may require semantic actions to execute before all children are parsed.</td><td>O herdado vem do pai ou dos irmãos e o filho precisa dele antes de ser processado. Num parser LR, a ação só corre na redução, tarde demais: daí produções auxiliares, pilhas ou tabelas globais [NB06].</td></tr><tr><td>l</td><td><b>B.</b> It models all possible execution paths through a program by connecting basic blocks.</td><td>A = SSA; C = DFG; D = AST. O grafo de fluxo de controlo liga blocos básicos por arestas de fluxo possível [NB08].</td></tr><tr><td>m</td><td><b>A.</b> Find which definitions can reach a use at runtime.</td><td>Uma definição alcança um uso se existir um caminho entre os dois sem redefinição da variável. B é propagação de constantes; C é alcançabilidade no grafo de fluxo de controlo [NB08].</td></tr><tr><td>n</td><td><b>B.</b> To learn about all possible program behaviors without running it.</td><td>Estática = sem executar, raciocinar sobre todos os comportamentos possíveis. C é análise dinâmica; D é só uma técnica (execução simbólica) [NB08].</td></tr><tr><td>o</td><td><b>A.</b> It may miss rare execution paths not tested.</td><td>A análise dinâmica só vê as execuções que observa: o que não foi exercitado fica por conhecer [NB08].</td></tr><tr><td>p</td><td><b>C.</b> Consistency</td><td>Consistência: construções semelhantes seguem regras semelhantes. Unicidade é haver uma só forma de escrever a mesma coisa [NB07].</td></tr></table></details>

<details class="sol long"><summary>Teste 2025/26 (X2)</summary><h4>Teste 2025/26 (X2)</h4><table><tr><th></th><th>Resposta</th><th>Porquê</th></tr><tr><td>a</td><td><b>C.</b> To annotate the AST with information such as types, scopes, and bindings.</td><td>A elaboração semântica enriquece a AST. B é análise léxica; D é análise sintática; A é a fase final [NB06].</td></tr><tr><td>b</td><td><b>B.</b> They can be recognized using finite automata or regular expressions.</td><td>Autómatos finitos e expressões regulares descrevem exatamente as linguagens regulares. “Only” estraga a opção A: os NFA também servem [NB02].</td></tr><tr><td>c</td><td><b>A.</b> Every RE can be converted into an equivalent FA and vice versa.</td><td>RE → ε-NFA (Thompson) → DFA (subconjuntos) → RE (eliminação de estados). São equivalentes [NB02].</td></tr><tr><td>d</td><td><b>B.</b> Each production has a single non-terminal symbol on the left-hand side.</td><td>É a definição: A → α, com um só não-terminal à esquerda, sem contexto à volta [NB04].</td></tr><tr><td>e</td><td><b>C.</b> It tightly couples semantic actions to the grammar, making maintenance difficult.</td><td>O acoplamento entre ações e gramática é o ponto fraco da SDT: mudar uma mexe na outra [NB06].</td></tr><tr><td>f</td><td><b>A.</b> Semantic actions are executed during parsing, avoiding a second semantic pass.</td><td>Faz tudo numa passagem: não constrói a árvore para depois a voltar a percorrer [NB06].</td></tr><tr><td>g</td><td><b>C.</b> A tree that preserves only semantically relevant structure, removing syntactic noise.</td><td>A opção A é a árvore de derivação (concreta). A AST deita fora parênteses, pontos e vírgulas e nós intermédios [NB06].</td></tr><tr><td>h</td><td><b>D.</b> AST-based elaboration is more modular, separates parsing from semantic analysis.</td><td>Modularidade: várias passagens independentes sobre a mesma árvore. Não é por velocidade (a SDT até poupa uma passagem) [NB06].</td></tr><tr><td>i</td><td><b>C.</b> To provide a declarative mechanism to attach semantic information to syntactic constructs.</td><td>Palavra-chave: declarativo. Diz-se o que vale cada atributo, não quando é calculado [NB06.4].</td></tr><tr><td>j</td><td><b>A.</b> They are computed from the attributes of the node’s children.</td><td>Sintetizado sobe (dos filhos para o pai); herdado desce ou vem do lado [NB06.4].</td></tr><tr><td>k</td><td><b>C.</b> It is derived from the dependency graph of attributes.</td><td>Faz-se uma ordenação topológica do grafo de dependências. Se houver um ciclo, não há ordem [NB06.4].</td></tr><tr><td>l</td><td><b>B.</b> Determining which blocks are not reachable from the entry block.</td><td>Com o grafo de fluxo de CONTROLO só se vê o que não é alcançável. Cuidado: o NB08 chama a isto “unreachable code” e reserva “dead code” para valores nunca usados, que se vê no DFG (opções C e D).</td></tr><tr><td>m</td><td><b>C.</b> Value production and consumption relationships between operations.</td><td>DFG: quem produz um valor e quem o consome. A é a parte de controlo do PDG; D é um grafo de chamadas [NB08].</td></tr><tr><td>n</td><td><b>C.</b> Exact reasoning about program behavior is generally undecidable.</td><td>Indecidibilidade (problema da paragem): nenhuma análise que termine sempre responde com exatidão a qualquer pergunta não trivial sobre programas [NB08].</td></tr><tr><td>o</td><td><b>A.</b> It includes all behaviors that may occur.</td><td>P ⊆ M: inclui todos os comportamentos reais e talvez alguns impossíveis. Não falha erros, mas pode dar falsos positivos. B e C são a sub-aproximação [NB08].</td></tr><tr><td>p</td><td><b>B.</b> Consistency</td><td>O NB07 dá exatamente este exemplo: funcionalidades novas com compatibilidade para trás levam a estilos desencontrados, ou seja, inconsistência.</td></tr></table></details>

## E6. Soluções das perguntas 2 e 3

### Famílias: pais, mães e filhos

<details class="sol long"><summary>a)</summary><div class="soltitle"><b>a)</b> Identify the inherited and synthesized attributes in the AG above, and explain the information they contain.</div><table><tr><th>Atributo</th><th>Tipo</th><th>O que guarda</th></tr>
<tr><td><code>apelido.txt</code></td><td>sintetizado</td><td>o texto do apelido, tirado do token</td></tr>
<tr><td><code>nomes.apel</code></td><td><b>herdado</b></td><td>o apelido da família, que desce para cada nome da lista</td></tr>
<tr><td><code>nomes.pares</code></td><td>sintetizado</td><td>lista de pares (nome, apelido) dos nomes já processados</td></tr>
<tr><td><code>filhos.pares</code></td><td>sintetizado</td><td>os pares de todos os filhos do casal</td></tr>
<tr><td><code>familia.pares</code></td><td>sintetizado</td><td>o mesmo, ao nível da família</td></tr></table>
<p><b>Como justificar:</b> é sintetizado quando a equação está na produção em que o símbolo aparece do lado <b>esquerdo</b> (o valor sobe). É herdado quando a equação está numa produção em que o símbolo aparece do lado <b>direito</b>: <code>nomes.apel = apelido.txt</code> (vem do irmão) e <code>nomes[2].apel = nomes[1].apel</code> (vem do pai).</p></details>

<details class="sol long"><summary>b)</summary><div class="soltitle"><b>b)</b> What is a valid evaluation order for the declared attributes?</div><p>Para cada família:</p><ol><li><code>apelido.txt</code></li><li><code>nomes.apel</code>, de cima para baixo (do <code>nomes</code> da raiz até ao mais fundo)</li><li><code>nomes.pares</code>, de baixo para cima (do mais fundo até à raiz da lista)</li><li><code>filhos.pares</code></li><li><code>familia.pares</code></li></ol>
<p><b>Porquê:</b> é uma ordenação topológica das dependências: <code>apelido.txt → nomes.apel → nomes.pares → filhos.pares → familia.pares</code>. As duas famílias são independentes, por isso a ordem entre elas é livre.</p>
<p><b>Detalhe que vale a pena escrever:</b> <code>nomes</code> depende de um irmão à <b>direita</b> (<code>apelido</code>). A gramática <b>não é L-atribuída</b>, e uma só travessia da esquerda para a direita não chega: é preciso visitar <code>apelido</code> primeiro.</p></details>

<details class="sol long"><summary>c)</summary><div class="soltitle"><b>c)</b> Draw the abstract syntax tree (AST) with the annotated attributes, resulting from processing the text with the given AG.</div><p>Verde ↑ = sintetizado, laranja ↓ = herdado. (Árvore gerada a partir da execução real da AG.)</p><figure class="wide"><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 1179 728" width="1179" height="728" role="img" aria-label="Árvore anotada do teste modelo" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="40" y1="309" x2="40" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="114" y1="309" x2="114" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="260" y1="654" x2="260" y2="684" style="stroke:#667" stroke-width="1.5"/><line x1="324" y1="569" x2="260" y2="599" style="stroke:#667" stroke-width="1.5"/><line x1="324" y1="569" x2="408" y2="599" style="stroke:#667" stroke-width="1.5"/><line x1="402" y1="469" x2="324" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="402" y1="469" x2="481" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="604" y1="424" x2="604" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="503" y1="354" x2="402" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="503" y1="354" x2="604" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="271" y1="254" x2="40" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="271" y1="254" x2="114" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="271" y1="254" x2="503" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="271" y1="139" x2="271" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="719" y1="209" x2="719" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="792" y1="209" x2="792" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="940" y1="339" x2="940" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="1114" y1="324" x2="1114" y2="384" style="stroke:#667" stroke-width="1.5"/><line x1="1027" y1="224" x2="940" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="1027" y1="224" x2="1114" y2="284" style="stroke:#667" stroke-width="1.5"/><line x1="873" y1="154" x2="719" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="873" y1="154" x2="792" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="873" y1="154" x2="1027" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="572" y1="84" x2="271" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="572" y1="84" x2="873" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="572" y1="29" x2="572" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="4" y="384" width="72" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="40" y="401" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="40" y="416" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;manuel&quot;</text><rect x="22" y="284" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="40" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pai</text><rect x="88" y="384" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="114" y="401" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="114" y="416" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;ana&quot;</text><rect x="95" y="284" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="114" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">mae</text><rect x="232" y="684" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="260" y="701" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="260" y="716" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Rosa&quot;</text><rect x="151" y="599" width="219" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="260" y="616" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">nomes</text><text x="159" y="631" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(Rosa, henriques)]</text><text x="159" y="646" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ apel = &quot;henriques&quot;</text><rect x="382" y="599" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="408" y="616" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="408" y="631" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Rui&quot;</text><rect x="214" y="499" width="219" height="70" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="324" y="516" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">nomes</text><text x="222" y="531" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(Rosa, henriques),</text><text x="222" y="546" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  (Rui, henriques)]</text><text x="222" y="561" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ apel = &quot;henriques&quot;</text><rect x="445" y="499" width="72" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="481" y="516" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="481" y="531" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Helena&quot;</text><rect x="293" y="384" width="219" height="85" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="402" y="401" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">nomes</text><text x="301" y="416" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(Rosa, henriques),</text><text x="301" y="431" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  (Rui, henriques), (Helena,</text><text x="301" y="446" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  henriques)]</text><text x="301" y="461" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ apel = &quot;henriques&quot;</text><rect x="557" y="499" width="93" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="604" y="516" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="604" y="531" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;henriques&quot;</text><rect x="529" y="384" width="149" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="604" y="401" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">apelido</text><text x="537" y="416" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ txt = &quot;henriques&quot;</text><rect x="393" y="284" width="219" height="70" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="503" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">filhos</text><text x="401" y="316" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(Rosa, henriques),</text><text x="401" y="331" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  (Rui, henriques), (Helena,</text><text x="401" y="346" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  henriques)]</text><rect x="162" y="184" width="219" height="70" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="271" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">familia</text><text x="170" y="216" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(Rosa, henriques),</text><text x="170" y="231" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  (Rui, henriques), (Helena,</text><text x="170" y="246" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  henriques)]</text><rect x="235" y="114" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="271" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">familias</text><rect x="690" y="284" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="719" y="301" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="719" y="316" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;jose&quot;</text><rect x="700" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="719" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pai</text><rect x="760" y="284" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="792" y="301" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="792" y="316" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;joana&quot;</text><rect x="774" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="792" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">mae</text><rect x="904" y="384" width="72" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="940" y="401" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="940" y="416" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;teresa&quot;</text><rect x="837" y="284" width="205" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="940" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">nomes</text><text x="845" y="316" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(teresa, sousa)]</text><text x="845" y="331" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ apel = &quot;sousa&quot;</text><rect x="1082" y="384" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1114" y="401" text-anchor="middle" xml:space="preserve" style="fill:#667">NOME</text><text x="1114" y="416" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;sousa&quot;</text><rect x="1054" y="284" width="121" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1114" y="301" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">apelido</text><text x="1062" y="316" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ txt = &quot;sousa&quot;</text><rect x="924" y="184" width="205" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1027" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">filhos</text><text x="932" y="216" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(teresa, sousa)]</text><rect x="770" y="114" width="205" height="40" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="873" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">familia</text><text x="778" y="146" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ pares = [(teresa, sousa)]</text><rect x="536" y="59" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="572" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">familias</text><rect x="547" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="572" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>Verde ↑ = sintetizado, laranja ↓ = herdado.</figcaption></figure>
<ul><li>A lista de nomes é <b>recursiva à esquerda</b>: o último nome (Helena) fica perto da raiz e o primeiro (Rosa) no fundo.</li><li><code>apel</code> é igual em todos os <code>nomes</code> da mesma família; <code>pares</code> cresce à medida que se sobe.</li><li>No papel podes abreviar: “(Rosa, h)” com a legenda h = henriques.</li></ul></details>

<details class="sol long"><summary>d)</summary><div class="soltitle"><b>d)</b> Extend the AG with the attributes, and the corresponding evaluation rules, needed to calculate the number of children per family.</div><p>Um atributo sintetizado <code>num</code>, que conta na lista e sobe até à família (só mostro o que se acrescenta):</p><pre><code>SA(familia) { num : int }
SA(filhos)  { num : int }
SA(nomes)   { num : int }

familia : pai "+" mae ":" filhos
ER { familia.num = filhos.num; }

filhos : nomes "-" apelido
ER { filhos.num = nomes.num; }

nomes : NOME
ER { nomes.num = 1; }
      | nomes "," NOME
ER { nomes[1].num = nomes[2].num + 1; }</code></pre><p>Para a entrada dada: 3 e 1.</p><p><b>Alternativa curta:</b> <code>familia.num = len(filhos.pares)</code> dá o mesmo valor, porque há um par por filho. A versão com contador mostra melhor que sabes definir atributos.</p></details>

<details class="sol long"><summary>e)</summary><div class="soltitle"><b>e)</b> Add a context condition to the AG to check whether all families have at least 2 children.</div><pre><code>familia : pai "+" mae ":" filhos
CC { filhos.num &gt;= 2 -&gt; "A familia tem menos de 2 filhos"; }</code></pre><p>A condição diz o que <b>tem de ser verdade</b>. Como está na produção de <code>familia</code>, é verificada para cada família. Com a entrada da alínea c) <b>falha</b>: a segunda família só tem a Teresa.</p></details>

### Horários de empregados

<details class="sol long"><summary>a)</summary><div class="soltitle"><b>a)</b> Write a context-free grammar (CFG) to recognize this language.</div><pre><code>start: employees schedule
employees: "employees" "{" employee+ "}"
employee: "employee" ID ":" STRING "preferences" "{" availability shift "}"
availability: "availability" ":" DATE ("," DATE)* ";"
shift: "preferredShift" ":" SHIFT ";"
schedule: "schedule" "{" assign* "}"
assign: "assign" ID "to" SHIFT "on" DATE ";"

SHIFT: "morning" | "afternoon" | "evening"
DATE: /\d{4}-\d{2}-\d{2}/
STRING: /"[^"]*"/
ID: /[a-zA-Z]\w*/
%import common.WS
%ignore WS</code></pre><ul><li>Uma regra por conceito (<code>availability</code>, <code>shift</code>): a AST fica logo organizada para as alíneas seguintes.</li><li><b>Assunções a escrever:</b> os turnos são morning, afternoon e evening (o exemplo só mostra dois); há pelo menos um empregado; o horário pode estar vazio.</li></ul></details>

<details class="sol long"><summary>b)</summary><div class="soltitle"><b>b)</b> Draw the abstract syntax tree (AST) resulting from processing the example under your CFG.</div><figure class="wide"><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 1662 283" width="1662" height="283" role="img" aria-label="AST do exemplo" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="376" y1="194" x2="264" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="376" y1="194" x2="376" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="376" y1="194" x2="488" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="590" y1="194" x2="590" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="313" y1="139" x2="36" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="313" y1="139" x2="142" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="313" y1="139" x2="376" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="313" y1="139" x2="590" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="915" y1="194" x2="859" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="915" y1="194" x2="971" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="1072" y1="194" x2="1072" y2="239" style="stroke:#667" stroke-width="1.5"/><line x1="870" y1="139" x2="666" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="870" y1="139" x2="750" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="870" y1="139" x2="915" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="870" y1="139" x2="1072" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="591" y1="84" x2="313" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="591" y1="84" x2="870" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="1249" y1="139" x2="1156" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="1249" y1="139" x2="1240" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="1249" y1="139" x2="1342" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="1519" y1="139" x2="1430" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="1519" y1="139" x2="1506" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="1519" y1="139" x2="1608" y2="169" style="stroke:#667" stroke-width="1.5"/><line x1="1384" y1="84" x2="1249" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="1384" y1="84" x2="1519" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="988" y1="29" x2="591" y2="59" style="stroke:#667" stroke-width="1.5"/><line x1="988" y1="29" x2="1384" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="4" y="169" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="36" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="36" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;alice&quot;</text><rect x="81" y="169" width="121" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="142" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">STRING</text><text x="142" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Alice Johnson&quot;</text><rect x="214" y="239" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="264" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="264" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-21&quot;</text><rect x="326" y="239" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="376" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="376" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-22&quot;</text><rect x="438" y="239" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="488" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="488" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-23&quot;</text><rect x="326" y="169" width="100" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="376" y="186" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">availability</text><rect x="550" y="239" width="79" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="590" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">SHIFT</text><text x="590" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;morning&quot;</text><rect x="564" y="169" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="590" y="186" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">shift</text><rect x="277" y="114" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="313" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">employee</text><rect x="641" y="169" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="666" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="666" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;bob&quot;</text><rect x="704" y="169" width="93" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="750" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">STRING</text><text x="750" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Bob Smith&quot;</text><rect x="809" y="239" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="859" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="859" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-24&quot;</text><rect x="921" y="239" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="971" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="971" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-25&quot;</text><rect x="865" y="169" width="100" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="915" y="186" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">availability</text><rect x="1033" y="239" width="79" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1072" y="256" text-anchor="middle" xml:space="preserve" style="fill:#667">SHIFT</text><text x="1072" y="271" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;evening&quot;</text><rect x="1047" y="169" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1072" y="186" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">shift</text><rect x="834" y="114" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="870" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">employee</text><rect x="552" y="59" width="79" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="591" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">employees</text><rect x="1124" y="169" width="65" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1156" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="1156" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;alice&quot;</text><rect x="1201" y="169" width="79" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1240" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">SHIFT</text><text x="1240" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;morning&quot;</text><rect x="1292" y="169" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1342" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="1342" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-21&quot;</text><rect x="1220" y="114" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1249" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">assign</text><rect x="1404" y="169" width="51" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1430" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="1430" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;bob&quot;</text><rect x="1467" y="169" width="79" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1506" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">SHIFT</text><text x="1506" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;evening&quot;</text><rect x="1558" y="169" width="100" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1608" y="186" text-anchor="middle" xml:space="preserve" style="fill:#667">DATE</text><text x="1608" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2025-03-24&quot;</text><rect x="1490" y="114" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1519" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">assign</text><rect x="1348" y="59" width="72" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1384" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">schedule</text><rect x="962" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="988" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>Árvore gerada pelo Lark.</figcaption></figure><p>As palavras-chave e a pontuação não aparecem: o Lark filtra os literais anónimos. Os tokens com nome ficam.</p></details>

<details class="sol long"><summary>c)</summary><div class="soltitle"><b>c)</b> Write an AST transformation (using, for instance, a Lark Transformer) to retrieve a dictionary from employee names to their availability.</div><pre><code>from lark import Transformer

class Availability(Transformer):
    def STRING(self, tok):
        return str(tok)[1:-1]              # tira as aspas

    def DATE(self, tok):
        return str(tok)

    def availability(self, dates):
        return dates                       # lista de datas

    def employee(self, children):
        _id, name, dates, _shift = children
        return (name, dates)

    def employees(self, pairs):
        return dict(pairs)

    def start(self, children):
        return children[0]                 # ignora o schedule</code></pre><p>Uso: <code>Availability().transform(tree)</code>. Resultado com o exemplo: o dicionário pedido, testado.</p><p><b>Raciocínio:</b> de baixo para cima. As datas viram lista, cada <code>employee</code> vira um par, <code>employees</code> vira dicionário.</p></details>

<details class="sol long"><summary>d)</summary><div class="soltitle"><b>d)</b> Validate (using, for instance, a Lark Visitor) whether a schedule specification is valid: all assigned employees exist in the list of employees; the assigned schedules are consistent with the availability and preferred shift.</div><pre><code>from lark.visitors import Interpreter

class Validator(Interpreter):
    def __init__(self):
        self.info = {}                     # id -&gt; (datas, turno preferido)
        self.errors = []

    # start, employees e schedule não precisam de método: o Interpreter
    # visita-lhes os filhos da esquerda para a direita (employees primeiro)

    def employee(self, tree):
        id_, _name, availability, shift = tree.children
        dates = {str(d) for d in availability.children}
        self.info[str(id_)] = (dates, str(shift.children[0]))

    def assign(self, tree):
        id_, shift, date = (str(c) for c in tree.children)
        if id_ not in self.info:
            self.errors.append(f"{id_}: employee does not exist")
            return
        dates, preferred = self.info[id_]
        if date not in dates:
            self.errors.append(f"{id_}: not available on {date}")
        if shift != preferred:
            self.errors.append(f"{id_}: prefers {preferred}, assigned to {shift}")</code></pre><p>Uso: <code>v = Validator(); v.visit(tree); v.errors</code> (lista vazia = válido).</p><ul><li><b>Porquê Interpreter:</b> visita os filhos da esquerda para a direita, por isso os empregados são registados antes de se verem as atribuições.</li><li>Com um <code>Visitor</code>, a ordem é de baixo para cima; seria mais seguro fazer duas passagens: uma para recolher, outra para verificar.</li></ul></details>

### Disciplinas e notas

<details class="sol long"><summary>a)</summary><div class="soltitle"><b>a)</b> Identify the inherited and synthesized attributes in the AG above, and explain the information they contain.</div><table><tr><th>Atributo</th><th>Tipo</th><th>O que guarda</th></tr>
<tr><td><code>courses.enrolled</code></td><td>sintetizado</td><td>dicionário disciplina → lista de alunos inscritos</td></tr>
<tr><td><code>course.name</code></td><td>sintetizado</td><td>nome da disciplina</td></tr>
<tr><td><code>course.enrolled</code></td><td>sintetizado</td><td>lista de alunos da disciplina</td></tr>
<tr><td><code>students.enrolled</code></td><td>sintetizado</td><td>lista de alunos a partir deste ponto da lista</td></tr>
<tr><td><code>student.name</code></td><td>sintetizado</td><td>nome do aluno</td></tr>
<tr><td><code>students.assigns</code>, <code>student.assigns</code></td><td><b>herdado</b></td><td>número de avaliações da disciplina (o INT do cabeçalho), que desce até cada aluno</td></tr></table>
<p><b>Justificação:</b> os sintetizados são definidos na produção do próprio símbolo, com valores dos filhos ou de tokens. Os <code>assigns</code> são definidos na produção do <b>pai</b> (<code>course</code> ou <code>students</code>) e descem.</p></details>

<details class="sol long"><summary>b)</summary><div class="soltitle"><b>b)</b> What is a valid evaluation order for the declared attributes?</div><p>Para cada <code>course</code>:</p><ol><li><code>course.name</code> (só depende do token) e <code>students.assigns</code> (do INT)</li><li><code>student.assigns</code> e <code>students[2].assigns</code>, de cima para baixo</li><li><code>student.name</code></li><li><code>students.enrolled</code>, de baixo para cima</li><li><code>course.enrolled</code></li><li><code>courses.enrolled</code>, da primeira disciplina para a última</li></ol>
<p>É uma ordem topológica; não é única. Por exemplo, <code>student.name</code> só depende do token e pode ser calculado em qualquer momento antes de <code>students.enrolled</code>. A gramática é <b>L-atribuída</b> (os herdados só vêm do pai ou de tokens), logo uma travessia em profundidade da esquerda para a direita chega.</p></details>

<details class="sol long"><summary>c)</summary><div class="soltitle"><b>c)</b> Draw the abstract syntax tree (AST) with the annotated attributes, resulting from processing the text with the given AG.</div><p>Verde ↑ = sintetizado, laranja ↓ = herdado.</p><figure class="wide"><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 1102 768" width="1102" height="768" role="img" aria-label="Árvore anotada do teste 2025/26" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="208" y1="609" x2="208" y2="654" style="stroke:#667" stroke-width="1.5"/><line x1="240" y1="524" x2="208" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="240" y1="524" x2="271" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="189" y1="469" x2="138" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="189" y1="469" x2="240" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="404" y1="679" x2="404" y2="724" style="stroke:#667" stroke-width="1.5"/><line x1="436" y1="609" x2="404" y2="654" style="stroke:#667" stroke-width="1.5"/><line x1="436" y1="609" x2="467" y2="654" style="stroke:#667" stroke-width="1.5"/><line x1="385" y1="554" x2="334" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="385" y1="554" x2="436" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="386" y1="469" x2="385" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="288" y1="384" x2="189" y2="414" style="stroke:#667" stroke-width="1.5"/><line x1="288" y1="384" x2="386" y2="414" style="stroke:#667" stroke-width="1.5"/><line x1="157" y1="299" x2="26" y2="329" style="stroke:#667" stroke-width="1.5"/><line x1="157" y1="299" x2="78" y2="329" style="stroke:#667" stroke-width="1.5"/><line x1="157" y1="299" x2="288" y2="329" style="stroke:#667" stroke-width="1.5"/><line x1="157" y1="214" x2="157" y2="244" style="stroke:#667" stroke-width="1.5"/><line x1="705" y1="609" x2="705" y2="654" style="stroke:#667" stroke-width="1.5"/><line x1="736" y1="524" x2="705" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="736" y1="524" x2="768" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="780" y1="439" x2="736" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="780" y1="439" x2="824" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="708" y1="384" x2="635" y2="414" style="stroke:#667" stroke-width="1.5"/><line x1="708" y1="384" x2="780" y2="414" style="stroke:#667" stroke-width="1.5"/><line x1="957" y1="679" x2="957" y2="724" style="stroke:#667" stroke-width="1.5"/><line x1="988" y1="609" x2="957" y2="654" style="stroke:#667" stroke-width="1.5"/><line x1="988" y1="609" x2="1020" y2="654" style="stroke:#667" stroke-width="1.5"/><line x1="1032" y1="524" x2="988" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="1032" y1="524" x2="1076" y2="584" style="stroke:#667" stroke-width="1.5"/><line x1="960" y1="469" x2="887" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="960" y1="469" x2="1032" y2="499" style="stroke:#667" stroke-width="1.5"/><line x1="960" y1="384" x2="960" y2="414" style="stroke:#667" stroke-width="1.5"/><line x1="834" y1="299" x2="708" y2="329" style="stroke:#667" stroke-width="1.5"/><line x1="834" y1="299" x2="960" y2="329" style="stroke:#667" stroke-width="1.5"/><line x1="678" y1="214" x2="523" y2="244" style="stroke:#667" stroke-width="1.5"/><line x1="678" y1="214" x2="576" y2="244" style="stroke:#667" stroke-width="1.5"/><line x1="678" y1="214" x2="834" y2="244" style="stroke:#667" stroke-width="1.5"/><line x1="418" y1="129" x2="157" y2="159" style="stroke:#667" stroke-width="1.5"/><line x1="418" y1="129" x2="678" y2="159" style="stroke:#667" stroke-width="1.5"/><line x1="418" y1="29" x2="418" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="4" y="329" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="26" y="346" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="26" y="361" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;EG&quot;</text><rect x="60" y="329" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="78" y="346" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="78" y="361" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2&quot;</text><rect x="109" y="499" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="138" y="516" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="138" y="531" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;John&quot;</text><rect x="186" y="654" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="208" y="671" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="208" y="686" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;10&quot;</text><rect x="179" y="584" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="208" y="601" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="249" y="584" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="271" y="601" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="271" y="616" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;12&quot;</text><rect x="210" y="499" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="240" y="516" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="128" y="414" width="121" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="189" y="431" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">student</text><text x="136" y="446" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ name = &quot;John&quot;</text><text x="136" y="461" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 2</text><rect x="305" y="584" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="334" y="601" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="334" y="616" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Jane&quot;</text><rect x="382" y="724" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="404" y="741" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="404" y="756" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;18&quot;</text><rect x="375" y="654" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="404" y="671" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="445" y="654" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="467" y="671" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="467" y="686" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;17&quot;</text><rect x="406" y="584" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="436" y="601" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="324" y="499" width="121" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="385" y="516" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">student</text><text x="332" y="531" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ name = &quot;Jane&quot;</text><text x="332" y="546" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 2</text><rect x="305" y="414" width="163" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="386" y="431" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">students</text><text x="313" y="446" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = [&quot;Jane&quot;]</text><text x="313" y="461" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 2</text><rect x="178" y="329" width="219" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="288" y="346" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">students</text><text x="186" y="361" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = [&quot;John&quot;, &quot;Jane&quot;]</text><text x="186" y="376" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 2</text><rect x="47" y="244" width="219" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="157" y="261" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">course</text><text x="55" y="276" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ name = &quot;EG&quot;</text><text x="55" y="291" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = [&quot;John&quot;, &quot;Jane&quot;]</text><rect x="58" y="159" width="198" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="157" y="176" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">courses</text><text x="66" y="191" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = {EG: [&quot;John&quot;,</text><text x="66" y="206" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  &quot;Jane&quot;]}</text><rect x="501" y="244" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="523" y="261" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="523" y="276" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;MF&quot;</text><rect x="557" y="244" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="576" y="261" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="576" y="276" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;3&quot;</text><rect x="606" y="414" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="635" y="431" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="635" y="446" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;John&quot;</text><rect x="686" y="654" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="705" y="671" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="705" y="686" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;7&quot;</text><rect x="676" y="584" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="705" y="601" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="746" y="584" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="768" y="601" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="768" y="616" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;12&quot;</text><rect x="708" y="499" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="736" y="516" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="802" y="499" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="824" y="516" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="824" y="531" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;20&quot;</text><rect x="751" y="414" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="780" y="431" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="647" y="329" width="121" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="708" y="346" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">student</text><text x="655" y="361" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ name = &quot;John&quot;</text><text x="655" y="376" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 3</text><rect x="858" y="499" width="58" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="887" y="516" text-anchor="middle" xml:space="preserve" style="fill:#667">ID</text><text x="887" y="531" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;Jane&quot;</text><rect x="935" y="724" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="957" y="741" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="957" y="756" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;37&quot;</text><rect x="928" y="654" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="957" y="671" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="998" y="654" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1020" y="671" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="1020" y="686" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;13&quot;</text><rect x="960" y="584" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="988" y="601" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="1054" y="584" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1076" y="601" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="1076" y="616" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;17&quot;</text><rect x="1003" y="499" width="58" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1032" y="516" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">grades</text><rect x="899" y="414" width="121" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="960" y="431" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">student</text><text x="907" y="446" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ name = &quot;Jane&quot;</text><text x="907" y="461" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 3</text><rect x="878" y="329" width="163" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="960" y="346" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">students</text><text x="886" y="361" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = [&quot;Jane&quot;]</text><text x="886" y="376" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 3</text><rect x="724" y="244" width="219" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="834" y="261" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">students</text><text x="732" y="276" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = [&quot;John&quot;, &quot;Jane&quot;]</text><text x="732" y="291" text-anchor="start" xml:space="preserve" style="fill:#c2410c" font-weight="700">↓ assigns = 3</text><rect x="569" y="159" width="219" height="55" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="678" y="176" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">course</text><text x="577" y="191" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ name = &quot;MF&quot;</text><text x="577" y="206" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = [&quot;John&quot;, &quot;Jane&quot;]</text><rect x="319" y="59" width="198" height="70" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="418" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">courses</text><text x="327" y="91" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">↑ enrolled = {EG: [&quot;John&quot;,</text><text x="327" y="106" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  &quot;Jane&quot;], MF: [&quot;John&quot;,</text><text x="327" y="121" text-anchor="start" xml:space="preserve" style="fill:#157a42" font-weight="700">  &quot;Jane&quot;]}</text><rect x="392" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="418" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>Verde ↑ = sintetizado, laranja ↓ = herdado.</figcaption></figure>
<ul><li>Repara nas duas recursões diferentes: <code>courses</code> é recursiva à <b>esquerda</b>, <code>students</code> é recursiva à <b>direita</b>, e <code>grades</code> à esquerda.</li><li><code>grades</code> não tem atributos: só mostra a estrutura.</li></ul></details>

<details class="sol long"><summary>d)</summary><div class="soltitle"><b>d)</b> Extend the AG with the attributes, and the corresponding evaluation rules, needed to calculate the average grade of each student in each course.</div><p><code>grades</code> passa a sintetizar a soma e o número de notas; <code>student</code> calcula a média:</p><pre><code>SA(grades)  { sum : int, count : int }
SA(student) { avg : float }

student : "(" ID "," grades ")"
ER { student.avg = grades.sum / grades.count; }

grades : INT
ER { grades.sum = int(INT);
     grades.count = 1; }
       | grades "," INT
ER { grades[1].sum = grades[2].sum + int(INT);
     grades[1].count = grades[2].count + 1; }</code></pre><p>Resultado: EG → John 11, Jane 17,5; MF → John 13, Jane 22,33 (o enunciado tem mesmo uma nota 37).</p>
<p><b>Se quiseres levar as médias até à raiz</b> (mais completo, mesmo esquema do <code>enrolled</code>):</p><pre><code>SA(students) { avgs : dict }
SA(course)   { avgs : dict }
SA(courses)  { avgs : dict }

students : student
ER { students.avgs = { student.name : student.avg }; }
         | student "," students
ER { students[1].avgs = { student.name : student.avg } | students[2].avgs; }

course : ID "," INT ":" students
ER { course.avgs = students.avgs; }

courses : courses ";" course
ER { courses[1].avgs = courses[2].avgs | { course.name : course.avgs }; }
        | course
ER { courses.avgs = { course.name : course.avgs }; }</code></pre></details>

<details class="sol long"><summary>e)</summary><div class="soltitle"><b>e)</b> Add a context condition to the AG to check whether students have the correct number of grades assigned.</div><pre><code>student : "(" ID "," grades ")"
CC { grades.count == student.assigns -&gt; "Numero de notas errado"; }</code></pre><p>É para isto que serve o herdado <code>assigns</code>: traz o número esperado até ao aluno, onde se compara com o número real. A entrada dada cumpre a condição; <code>EG , 2 : (John, 10)</code> daria erro.</p></details>

### Labirinto em grelha

<details class="sol long"><summary>a)</summary><div class="soltitle"><b>a)</b> Write a context-free grammar (CFG) to recognize this language.</div><pre><code>start: size begin penalty bonus instructions
size: "size" ":" INT "x" INT ";"
begin: "start" ":" pos ";"
penalty: "penalty" ":" positions ";"
bonus: "bonus" ":" positions ";"
positions: (pos ("," pos)*)?
pos: INT INT
instructions: "instructions" ":" MOVE* ";"

MOVE: "U" | "D" | "L" | "R"
%import common.INT
%import common.WS
%ignore WS</code></pre><ul><li><code>start</code> é a regra inicial do Lark, por isso a posição de partida chama-se <code>begin</code>.</li><li>Assunção: as listas de posições e de instruções podem ser vazias.</li></ul></details>

<details class="sol long"><summary>b)</summary><div class="soltitle"><b>b)</b> Draw the abstract syntax tree (AST) resulting from processing the example under your CFG.</div><figure class="wide"><svg xmlns="http://www.w3.org/2000/svg" class="tree" viewBox="0 0 1214 298" width="1214" height="298" role="img" aria-label="AST do exemplo" font-family="ui-monospace,Consolas,monospace" font-size="11.5"><line x1="54" y1="84" x2="26" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="54" y1="84" x2="82" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="159" y1="139" x2="134" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="159" y1="139" x2="184" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="159" y1="84" x2="159" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="257" y1="209" x2="232" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="257" y1="209" x2="282" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="355" y1="209" x2="330" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="355" y1="209" x2="380" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="453" y1="209" x2="428" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="453" y1="209" x2="478" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="355" y1="139" x2="257" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="355" y1="139" x2="355" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="355" y1="139" x2="453" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="355" y1="84" x2="355" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="551" y1="209" x2="526" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="551" y1="209" x2="576" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="649" y1="209" x2="624" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="649" y1="209" x2="674" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="209" x2="722" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="209" x2="772" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="845" y1="209" x2="820" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="845" y1="209" x2="870" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="943" y1="209" x2="918" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="943" y1="209" x2="968" y2="254" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="139" x2="551" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="139" x2="649" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="139" x2="747" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="139" x2="845" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="139" x2="943" y2="184" style="stroke:#667" stroke-width="1.5"/><line x1="747" y1="84" x2="747" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="1104" y1="84" x2="1020" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="1104" y1="84" x2="1076" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="1104" y1="84" x2="1132" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="1104" y1="84" x2="1188" y2="114" style="stroke:#667" stroke-width="1.5"/><line x1="579" y1="29" x2="54" y2="59" style="stroke:#667" stroke-width="1.5"/><line x1="579" y1="29" x2="159" y2="59" style="stroke:#667" stroke-width="1.5"/><line x1="579" y1="29" x2="355" y2="59" style="stroke:#667" stroke-width="1.5"/><line x1="579" y1="29" x2="747" y2="59" style="stroke:#667" stroke-width="1.5"/><line x1="579" y1="29" x2="1104" y2="59" style="stroke:#667" stroke-width="1.5"/><rect x="4" y="114" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="26" y="131" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="26" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;10&quot;</text><rect x="60" y="114" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="82" y="131" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="82" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;10&quot;</text><rect x="32" y="59" width="44" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="54" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">size</text><rect x="116" y="184" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="134" y="201" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="134" y="216" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;5&quot;</text><rect x="165" y="184" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="184" y="201" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="184" y="216" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;5&quot;</text><rect x="140" y="114" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="159" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="134" y="59" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="159" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">begin</text><rect x="214" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="232" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="232" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2&quot;</text><rect x="263" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="282" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="282" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;3&quot;</text><rect x="238" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="257" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="312" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="330" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="330" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;5&quot;</text><rect x="361" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="380" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="380" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;4&quot;</text><rect x="336" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="355" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="410" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="428" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="428" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;2&quot;</text><rect x="459" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="478" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="478" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;6&quot;</text><rect x="434" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="453" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="316" y="114" width="79" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="355" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">positions</text><rect x="322" y="59" width="65" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="355" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">penalty</text><rect x="508" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="526" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="526" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;1&quot;</text><rect x="557" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="576" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="576" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;3&quot;</text><rect x="532" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="551" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="606" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="624" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="624" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;6&quot;</text><rect x="655" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="674" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="674" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;6&quot;</text><rect x="630" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="649" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="704" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="722" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="722" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;4&quot;</text><rect x="753" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="772" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="772" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;4&quot;</text><rect x="728" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="747" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="802" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="820" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="820" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;7&quot;</text><rect x="851" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="870" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="870" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;6&quot;</text><rect x="826" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="845" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="900" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="918" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="918" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;6&quot;</text><rect x="949" y="254" width="37" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="968" y="271" text-anchor="middle" xml:space="preserve" style="fill:#667">INT</text><text x="968" y="286" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;4&quot;</text><rect x="924" y="184" width="37" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="943" y="201" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">pos</text><rect x="708" y="114" width="79" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="747" y="131" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">positions</text><rect x="722" y="59" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="747" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">bonus</text><rect x="998" y="114" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1020" y="131" text-anchor="middle" xml:space="preserve" style="fill:#667">MOVE</text><text x="1020" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;U&quot;</text><rect x="1054" y="114" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1076" y="131" text-anchor="middle" xml:space="preserve" style="fill:#667">MOVE</text><text x="1076" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;L&quot;</text><rect x="1110" y="114" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1132" y="131" text-anchor="middle" xml:space="preserve" style="fill:#667">MOVE</text><text x="1132" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;R&quot;</text><rect x="1166" y="114" width="44" height="40" rx="7" style="fill:#f3f3f3;stroke:#bbb" stroke-width="1.4"/><text x="1188" y="131" text-anchor="middle" xml:space="preserve" style="fill:#667">MOVE</text><text x="1188" y="146" text-anchor="middle" xml:space="preserve" style="fill:#111">&quot;R&quot;</text><rect x="1054" y="59" width="100" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="1104" y="76" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">instructions</text><rect x="554" y="4" width="51" height="25" rx="7" style="fill:#fff;stroke:#222" stroke-width="1.4"/><text x="579" y="21" text-anchor="middle" xml:space="preserve" style="fill:#111" font-weight="700">start</text></svg><figcaption>Árvore gerada pelo Lark.</figcaption></figure></details>

<details class="sol long"><summary>c)</summary><div class="soltitle"><b>c)</b> Validate (using, for instance, a Lark Visitor or Interpreter) whether a grid declaration is valid: the start, penalty and bonus positions are within the size of the grid; they must not overlap with each other.</div><pre><code>from lark.visitors import Interpreter

class GridValidator(Interpreter):
    def __init__(self):
        self.seen = {}                     # posição -&gt; quem a ocupa
        self.errors = []

    def size(self, tree):                  # visitado primeiro: é o 1.º filho de start
        self.w, self.h = (int(t) for t in tree.children)

    def begin(self, tree):
        self.kind = "start"
        self.visit_children(tree)

    def penalty(self, tree):
        self.kind = "penalty"
        self.visit_children(tree)

    def bonus(self, tree):
        self.kind = "bonus"
        self.visit_children(tree)

    def pos(self, tree):
        x, y = (int(t) for t in tree.children)
        if not (1 &lt;= x &lt;= self.w and 1 &lt;= y &lt;= self.h):
            self.errors.append(f"{self.kind} {x} {y}: outside the grid")
        if (x, y) in self.seen:
            self.errors.append(f"{self.kind} {x} {y}: overlaps {self.seen[(x, y)]}")
        self.seen[(x, y)] = self.kind</code></pre><ul><li><b>Assunção a escrever:</b> as coordenadas vão de 1 a 10. O enunciado não diz se começam em 0 ou 1.</li><li>Um só método <code>pos</code> chega para as três secções: o atributo <code>kind</code> diz em qual estamos (funciona como um atributo herdado).</li></ul></details>

<details class="sol long"><summary>d)</summary><div class="soltitle"><b>d)</b> Write an AST transformation (using, for instance, a Lark Transformer) to retrieve the points obtained from following the instructions. Each bonus position gives 1 point, and each penalty position takes 1 point. You can assume the instructions do not move outside the grid.</div><pre><code>from lark import Transformer

class Points(Transformer):
    STEP = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}

    INT = int                              # cada token INT passa a int

    def pos(self, children):
        return tuple(children)             # (x, y)

    def begin(self, children):
        return children[0]

    def positions(self, children):
        return set(children)

    penalty = bonus = begin                # ficam com o conjunto de posições

    def instructions(self, moves):
        return [str(m) for m in moves]

    def start(self, children):
        _size, (x, y), penalty, bonus, moves = children
        points = 0
        for m in moves:
            dx, dy = self.STEP[m]
            x, y = x + dx, y + dy
            if (x, y) in bonus:
                points += 1
            if (x, y) in penalty:
                points -= 1
        return points</code></pre><p>No exemplo: (5,4) −1, (4,4) +1, (5,4) −1, (6,4) +1 = <b>0</b>.</p><ul><li>U diminui o y: confirma-se no enunciado, (5,5) → (5,4).</li><li>Passar duas vezes na mesma casa conta duas vezes: (5,4) é penalizada duas vezes no exemplo.</li><li>O cálculo fica em <code>start</code> porque só aí estão juntas a posição, as listas e as instruções.</li></ul></details>

# F. Revisão rápida

## F1. O teste em 6 linhas

- **5/1/2027, 14:00.** 2 horas, 20 valores, em inglês.
- Pergunta 1: 16 × 0,5; errada −0,1. **Responde a todas.**
- Pergunta 2: gramática de atributos, 5 valores.
- Pergunta 3: gramática, AST, cálculo e validação em Lark, 7 valores.
- Tempo: 30 + 35 + 45 + 10.
- Mínimo de 10 no teste e no projeto.

## F2. Definições numa página

| Termo | Definição curta | Fonte |
|---|---|---|
| Linguagem formal | conjunto de palavras sobre um alfabeto | NB1 |
| Regular | reconhecida por autómato finito = expressão regular | NB2 |
| CFG (gramática) | um só não terminal à esquerda | NB4 |
| Ambígua | uma palavra com duas árvores | NB4 |
| Autómato de pilha | autómato finito + pilha; mais expressivo do que o finito | NB4 |
| LL(1) / LR(1) | de cima para baixo / de baixo para cima, com 1 token de avanço | NB5 |
| SDT | ações semânticas durante o parsing | NB6 |
| AST | só a estrutura com significado | NB5, NB6 |
| Elaboração semântica | anotar a AST com tipos, âmbitos e ligações | NB6 |
| Sintetizado / herdado | calcula-se a partir dos filhos / vem do pai ou dos irmãos | NB6 |
| Ordem de avaliação | ordenação topológica do grafo de dependências | NB6 |
| Consistência | problemas análogos, soluções semelhantes | NB7 |
| CFG (grafo) | caminhos possíveis entre blocos básicos | NB8 |
| DFG | quem produz e quem usa cada valor | NB8 |
| PDG | dados + controlo | NB8 |
| Definições alcançáveis | que atribuições podem chegar a um uso | NB8 |
| Sobre-aproximação | inclui todos os comportamentos possíveis; sólida | NB8 |
| Sub-aproximação | só comportamentos reais; completa | NB8 |
| LSP | protocolo entre editor e servidor de linguagem | NB9 |

## F3. Pergunta 2 em cartão

```
SA(x) { a : int }            # sintetizado: sobe
IA(x) { b : str }            # herdado: desce
x : x "," ID
ER { x[1].a = x[2].a + 1;    # x[1] = pai, x[2] = filho
     x[2].b = x[1].b; }
CC { str(ID) != "" -> "mensagem"; }     # o que TEM de ser verdade
  | ID
ER { x.a = 1; }              # ordem: tokens, herdados, sintetizados
```

## F4. Pergunta 3 em cartão

```python
class T(Transformer):            # calcular: cada método devolve um valor
    ID = str
    INT = int
    def pair(self, c):  return (c[0], c[1])
    def start(self, c): return dict(c)

class V(Interpreter):            # validar: acumular erros
    def __init__(self):
        self.known, self.errors = set(), []
    def decl(self, tree):
        self.known.add(str(tree.children[0]))
    def use(self, tree):
        if str(tree.children[0]) not in self.known:
            self.errors.append("undeclared")
```

## F5. Armadilhas

- **Visitor:** `visit()` vai de **baixo para cima**; `visit_topdown()` é o contrário.
- **CFG** pode ser gramática ou grafo. Vê o contexto.
- **Código morto** com o grafo de fluxo de controlo = blocos inalcançáveis.
- **Sólida** = sem falsos negativos. **Completa** = sem falsos positivos.
- Várias derivações não são ambiguidade; várias **árvores** são.
- Um NFA **não** é mais expressivo do que um DFA. Um autómato de pilha não determinista **é** mais expressivo do que o determinista.
- *Reduce* → a ação corre com os filhos já prontos: bom para sintetizados, mau para herdados.

## F6. Antes de entregar

- ☐ 16 escolhas múltiplas respondidas e assunções escritas
- ☐ Atributos novos declarados (`SA`, `IA`); regras em **cada** alternativa; índices certos
- ☐ `%ignore WS` e todos os terminais definidos; a validação cobre **todas** as condições
