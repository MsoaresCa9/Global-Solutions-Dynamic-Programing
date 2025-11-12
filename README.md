# Global-Solutions-Dynamic-Programing
# Integrantes: Caio Soares Rossini (RM555084), Enzo Motta (RM555372) e Gabriel Danius(RM555747)
# 🚀 Projeto Global Solution: Otimizador de Portfólio (Dynamic Programming)

**Disciplina: Dynamic Programming** **Tema: Repensando hoje as profissões do amanhã**

Este projeto é uma solução híbrida que combina **interatividade do usuário** com **otimização de algoritmos** para resolver um desafio alinhado à Global Solution.

---

## 🌎 O Tema: ODS 4 e 8

O desafio é baseado no tema "Repensando as Profissões do Amanhã", com foco direto nos **Objetivos de Desenvolvimento Sustentável (ODS) da ONU**:

* **ODS 4: Educação de Qualidade:** Otimizar a oferta de cursos de capacitação.
* **ODS 8: Trabalho Decente e Crescimento Econômico:** Preparar profissionais para as novas demandas do mercado, impulsionadas por IA e novas tecnologias.

## 💡 O Que o Projeto Faz? (O Modelo Híbrido)

Este não é um programa comum. Ele é dividido em **três partes** para criar uma experiência interativa e, ao mesmo tempo, provar o valor da Programação Dinâmica:

1.  **Parte 1: Construtor Manual (Interativo)**
    * O usuário define um orçamento (Capacidade).
    * Ele explora uma lista de 22 cursos, recebendo **feedback dinâmico** sobre o papel do profissional e o **uso ético da IA** em cada área.
    * O usuário monta seu *próprio* portfólio manualmente, curso por curso.

2.  **Parte 2: Otimizador "IA" (Requisitos Acadêmicos)**
    * Após o usuário finalizar, o programa roda os algoritmos de Dynamic Programming (Problema da Mochila) para encontrar a **solução ótima** com o *mesmo* orçamento.
    * Esta parte cumpre todos os 5 requisitos da disciplina (Formulação, Ordenação, Recursão, Memoização, Mochila).

3.  **Parte 3: Relatório Comparativo (A Prova de Valor)**
    * O programa apresenta um relatório final lado a lado: **"Seu Portfólio vs. Portfólio Otimizado"**.
    * Isso demonstra na prática o quanto a Programação Dinâmica é mais eficiente que a intuição humana para resolver problemas de otimização complexos.

---

## ⚙️ Como Executar

1.  Certifique-se de ter o Python 3 e a biblioteca Pandas instalada:
    ```bash
    pip install pandas
    ```
2.  Clone este repositório.
3.  Execute o script principal:
    ```bash
    python nome_do_seu_arquivo.py
    ```
4.  Siga as instruções no console:
    * Defina seu orçamento.
    * Digite o **ID** do curso para analisá-lo.
    * Digite **'s'** para adicionar ao seu portfólio.
    * Digite **'v'** para ver seu portfólio atual a qualquer momento.
    * Digite **'f'** para finalizar e rodar o otimizador.

---

## 🔬 Explicação das Funções e Estruturas (Requisito: 2,0)

O código é dividido em 3 partes principais, orquestradas pela função `main()`.

### 1. Funções de Orquestração e Dados

* `main()`
    * **Propósito:** É a função principal que "orquestra" todo o fluxo do programa.
    * **O que faz:**
        1.  Chama `criar_banco_de_cursos()` para carregar os dados.
        2.  Chama `parte_1_interativa()` e armazena os resultados do usuário.
        3.  Chama `parte_2_otimizador_dp()` para rodar a solução acadêmica.
        4.  Chama `parte_3_relatorio_comparativo()` para exibir o resultado final.

* `criar_banco_de_cursos()`
    * **Propósito:** Atua como o "banco de dados" do projeto.
    * **O que faz:** Retorna um dicionário gigante contendo os 22 cursos. Cada curso tem um ID e uma estrutura (nome, custo, impacto, função, ia_etica).

### 2. Funções da Parte 1 (Interatividade)

* `parte_1_interativa(db_cursos)`
    * **Propósito:** Gerencia todo o loop de interação com o usuário.
    * **O que faz:**
        1.  Pergunta ao usuário qual é o seu `capacidade_total` (orçamento).
        2.  Entra em um loop `while True` que exibe o menu de seleção.
        3.  Chama `_mostrar_lista_interativa()` para exibir os cursos.
        4.  Processa as entradas do usuário ('f', 'v', ou um ID de curso).
        5.  Chama `_exibir_detalhes_curso()` se um ID for selecionado.
        6.  Verifica se o curso cabe no orçamento.
        7.  Permite ao usuário "cadastrar" o curso, atualizando o `custo_atual` e o `portfolio_usuario`.
        8.  Retorna o portfólio, custos e impacto final do usuário.

* `_mostrar_lista_interativa(...)`
    * **Propósito:** Função auxiliar para exibir o menu de cursos de forma limpa.
    * **O que faz:** Itera pelo `db_cursos` e imprime o ID, Nome e Custo. Marca os cursos que já estão no `portfolio_usuario`.

* `_exibir_detalhes_curso(curso)`
    * **Propósito:** Exibe o "feedback dinâmico" (a principal exigência de interatividade).
    * **O que faz:** Recebe um dicionário `curso` e imprime de forma formatada seu **Impacto (Peso)**, **Função Profissional** e **Análise de IA Ética**.

* `_ver_portfolio_parcial(...)`
    * **Propósito:** Permite ao usuário checar suas escolhas (comando 'v').
    * **O que faz:** Itera pelo `portfolio_usuario` e imprime os cursos já cadastrados e o custo total parcial.

### 3. Funções da Parte 2 (Requisitos Acadêmicos)

Esta seção executa os 5 requisitos obrigatórios da disciplina.

* `parte_2_otimizador_dp(db_cursos, capacidade_total)`
    * **Propósito:** Executar e encapsular todos os algoritmos acadêmicos.
    * **O que faz:**
        1.  **Cumpre o REQUISITO 1 (Formulação do Problema):** Imprime no console a definição do problema (Entrada, Objetivo, Saída).
        2.  Converte o dicionário de cursos em uma lista de tuplas, formato que os algoritmos de DP entendem.
        3.  **Cumpre o REQUISITO 2 (Ordenação):** Chama a função `merge_sort()`.
        4.  **Cumpre os REQUISITOS 3 e 4:** Chama a função `otimizar_portfolio_cursos()` para resolver o Problema da Mochila.
        5.  Processa o resultado (uma lista de nomes) e retorna o portfólio ótimo completo.

* `merge_sort(items)` e `_merge(left, right)`
    * **Propósito:** Implementar um algoritmo de ordenação eficiente.
    * **O que faz:**
        * **Cumpre o REQUISITO 2 (Estrutura de Ordenação):** Implementa o Merge Sort.
        * **Cumpre o REQUISITO 3 (Recursão):** A função `merge_sort` se chama recursivamente, dividindo a lista ao meio até o caso base (lista de 1 item). A função `_merge` então combina as listas de forma ordenada.


* `otimizar_portfolio_cursos(cursos, capacidade, n, memo)`
    * **Propósito:** Esta é a **função central** da disciplina. Ela resolve o Problema da Mochila 0/1.
    * **O que faz:**
        * **Cumpre o REQUISITO 4 (Uso da Ideia da Mochila):** A lógica decide, para cada curso, se é mais vantajoso "incluí-lo" na mochila (se couber) ou "não incluí-lo", buscando sempre o maior `impacto` total.
        * **Cumpre o REQUISITO 3 (Recursão e Memoização):**
            * **Recursão:** A função se chama recursivamente para o próximo item (`n-1`). O caso base é quando `n == 0` (sem cursos) ou `capacidade == 0` (sem orçamento).
            * **Memoização:** Ela usa um dicionário `memo` para armazenar resultados já calculados. A chave `estado = (n, capacidade)` é checada no início da função. Se o resultado para esse estado já existe, ele é retornado imediatamente, evitando recálculo e tornando a função exponencialmente mais rápida.


### 4. Função da Parte 3 (Relatório)

* `parte_3_relatorio_comparativo(...)`
    * **Propósito:** Apresentar os resultados de forma clara.
    * **O que faz:**
        * **Cumpre o REQUISITO 5 (Estrutura de Saída):** Recebe os dados do portfólio do usuário e do portfólio ótimo.
        * Utiliza a biblioteca **Pandas** para criar DataFrames formatados, mostrando os dois portfólios lado a lado.
        * Imprime um sumário comparando o Custo Total e o Impacto Total de ambas as soluções.
        * Apresenta a **Conclusão**, destacando a diferença de impacto (em pontos) que o otimizador alcançou, provando o valor da Programação Dinâmica.
