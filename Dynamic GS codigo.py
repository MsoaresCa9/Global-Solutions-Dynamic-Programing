import pandas as pd
import time
from typing import List, Tuple, Dict

# (Contém os 22 cursos, custos, impactos e descrições)
def criar_banco_de_cursos() -> Dict[str, Dict]:
    """
    Cria o "banco de dados" de cursos com as informações detalhadas.
    """
    return {
        # Formato: "id": {"nome", "custo", "impacto", "funcao", "ia_etica"}
        "1": {
            "nome": "IA Generativa Aplicada", "custo": 45, "impacto": 95,
            "funcao": "Criar novos conteúdos (texto, imagem, código). É o próprio 'sistema de IA'.",
            "ia_etica": "Garantir transparência (informar quando o conteúdo é gerado por IA) e evitar a criação de desinformação."
        },
        "2": {
            "nome": "Análise de Big Data (ODS 8)", "custo": 50, "impacto": 90,
            "funcao": "Extrair insights valiosos de grandes volumes de dados para alimentar os modelos.",
            "ia_etica": "Anonimização de dados pessoais e garantia de que os modelos não criem vieses discriminatórios."
        },
        "3": {
            "nome": "Cibersegurança Avançada", "custo": 60, "impacto": 85,
            "funcao": "Proteger os sistemas de IA contra-ataques (ex: envenenamento de dados).",
            "ia_etica": "A IA atua como aliada para prever e bloquear ataques, garantindo a privacidade dos dados dos usuários."
        },
        "4": {
            "nome": "Computação em Nuvem (Multi-Cloud)", "custo": 45, "impacto": 80,
            "funcao": "Gerenciar a infraestrutura onde os sistemas de IA rodam (AWS, Azure, Google Cloud).",
            "ia_etica": "A IA ajuda a otimizar o uso de recursos na nuvem, reduzindo o consumo de energia (ODS 9)."
        },
        "5": {
            "nome": "Desenvolvimento de IoT", "custo": 35, "impacto": 70,
            "funcao": "Coletar dados do mundo real (sensores, câmeras) que os modelos de IA utilizam.",
            "ia_etica": "Garantir a privacidade, pois a IoT coleta dados do ambiente físico, exigindo consentimento claro."
        },
        "6": {
            "nome": "Engenharia de Prompt", "custo": 20, "impacto": 60,
            "funcao": "A arte de 'conversar' com a IA Generativa para obter os melhores resultados.",
            "ia_etica": "Evitar a criação de 'jailbreaks' (burlar as travas de segurança da IA) para gerar conteúdo odioso."
        },
        "7": {
            "nome": "Liderança de Times Remotos (ODS 8)", "custo": 30, "impacto": 75,
            "funcao": "Gerenciar equipes distribuídas, garantindo produtividade e bem-estar.",
            "ia_etica": "A IA *não* deve ser usada para vigilância invasiva, mas sim para apoiar o colaborador."
        },
        "8": {
            "nome": "Inteligência Emocional (ODS 4)", "custo": 25, "impacto": 80,
            "funcao": "Habilidade humana essencial em um mundo onde tarefas técnicas são automatizadas.",
            "ia_etica": "A IA pode atuar como um 'tutor' em simulações de conversas difíceis, ajudando a treinar empatia."
        },
        "9": {
            "nome": "Gestão Ágil de Projetos", "custo": 30, "impacto": 65,
            "funcao": "Entregar valor de forma rápida. Essencial para projetos de IA, que são experimentais.",
            "ia_etica": "A IA pode ajudar a prever prazos, mas deve ser usada como *suporte* à decisão, e não como ferramenta de pressão."
        },
        "10": {
            "nome": "Blockchain e Criptoativos", "custo": 55, "impacto": 70,
            "funcao": "Garantir a veracidade e a imutabilidade de dados de forma descentralizada.",
            "ia_etica": "IA + Blockchain podem criar sistemas de auditoria transparentes para verificar se uma IA foi justa."
        },
        "11": {
            "nome": "Automação Robótica (RPA)", "custo": 40, "impacto": 75,
            "funcao": "Criar 'robôs' de software que imitam tarefas humanas repetitivas.",
            "ia_etica": "A automação deve (ODS 8) *aumentar* a capacidade do funcionário, e a empresa deve *requalificar* os funcionários."
        },
        "12": {
            "nome": "Marketing Digital e SEO", "custo": 35, "impacto": 50,
            "funcao": "Posicionar marcas e produtos na internet usando análise de dados.",
            "ia_etica": "A IA cria anúncios, mas exige transparência (não usar 'dark patterns') e evitar anúncios discriminatórios."
        },
        "13": {
            "nome": "UX/UI Focado em Acessibilidade (ODS 4)", "custo": 40, "impacto": 65,
            "funcao": "Desenhar interfaces fáceis de usar por *todas* as pessoas, incluindo deficientes.",
            "ia_etica": "A IA pode ajudar a verificar a acessibilidade, simulando leitores de tela ou gerando legendas (ODS 4)."
        },
        "14": {
            "nome": "Finanças Descentralizadas (DeFi)", "custo": 50, "impacto": 60,
            "funcao": "Recriar o sistema financeiro (empréstimos, seguros) usando blockchain.",
            "ia_etica": "A IA pode atuar como 'analista de risco', mas deve proteger o consumidor contra fraudes e volatilidade."
        },
        "15": {
            "nome": "Sustentabilidade (ESG) nos Negócios", "custo": 30, "impacto": 88,
            "funcao": "Implementar práticas ambientais, sociais e de governança (Alinhado aos ODS).",
            "ia_etica": "A IA deve analisar dados para encontrar problemas reais e medir o progresso, sem ser usada para 'greenwashing'."
        },
        "16": {
            "nome": "Computação Quântica (Básico)", "custo": 65, "impacto": 85,
            "funcao": "Entender o próximo paradigma da computação que pode quebrar a criptografia atual.",
            "ia_etica": "Preparar a sociedade para a 'ameaça quântica' e direcionar seu poder para o bem comum (ODS 3 - Saúde)."
        },
        "17": {
            "nome": "Bioinformática", "custo": 70, "impacto": 82,
            "funcao": "Aplicar a ciência da computação para entender dados biológicos (DNA, proteínas).",
            "ia_etica": "Garantir o consentimento e a privacidade dos dados genéticos (evitando discriminação genética)."
        },
        "18": {
            "nome": "DevOps e SRE", "custo": 45, "impacto": 85,
            "funcao": "Garantir que os sistemas (incluindo IAs) fiquem no ar, sejam rápidos e confiáveis.",
            "ia_etica": "A 'AIOps' usa IA para prever falhas em sistemas, garantindo a disponibilidade de serviços essenciais."
        },
        "19": {
            "nome": "Arquitetura de Microsserviços", "custo": 50, "impacto": 78,
            "funcao": "Desenhar sistemas complexos (como a Netflix) como um conjunto de pequenos serviços.",
            "ia_etica": "Permitir rastrear *onde* e *por que* uma decisão de IA foi tomada (explicabilidade)."
        },
        "20": {
            "nome": "Machine Learning Ops (MLOps)", "custo": 55, "impacto": 80,
            "funcao": "Gerencia o ciclo de vida do modelo de IA (treinamento, teste, deploy, monitoramento).",
            "ia_etica": "Monitorar o modelo em produção para detectar 'viés' (bias), garantindo que o modelo seja justo."
        },
        "21": {
            "nome": "Análise Preditiva", "custo": 60, "impacto": 75,
            "funcao": "Usar dados históricos para prever tendências futuras (ex: prever vendas, risco de um paciente).",
            "ia_etica": "As previsões não devem ser sentenças (ex: 'você *vai* ter uma doença'), mas sim ferramentas de apoio."
        },
        "22": {
            "nome": "Realidade Virtual e Aumentada", "custo": 65, "impacto": 75,
            "funcao": "Criar ambientes digitais imersivos (VR) ou sobrepor informação ao mundo real (AR).",
            "ia_etica": "Focar em educação e treinamento (ODS 4), protegendo contra a coleta de dados biométricos."
        }
    }


# --- FUNÇÕES DA PARTE 1: INTERATIVIDADE DO USUÁRIO ---

def _mostrar_lista_interativa(db_cursos, portfolio_usuario):
    """Mostra a lista de cursos para seleção, marcando os já escolhidos."""
    print("\n--- Cursos Disponíveis (ID, Nome, Custo) ---")
    nomes_no_portfolio = [c['nome'] for c in portfolio_usuario]

    for id, curso in db_cursos.items():
        marcador = "   [JÁ CADASTRADO]" if curso['nome'] in nomes_no_portfolio else ""
        print(f"  [{id}] {curso['nome']} (Custo: {curso['custo']}){marcador}")


def _exibir_detalhes_curso(curso):
    """Mostra o feedback dinâmico sobre o curso (IA e Ética)."""
    print(f"\n--- 🔎 Detalhes de: {curso['nome']} ---")
    print("\n[INFORMAÇÃO DINÂMICA REVELADA]")
    print(f"  **Peso (Impacto ODS):** {curso['impacto']} / 100")
    print(f"  **Custo (Orçamento):** {curso['custo']}")
    print("\n  **Função Profissional:**")
    print(f"    {curso['funcao']}")
    print("\n  **Como a IA ajuda de forma Ética (ODS):**")
    print(f"    {curso['ia_etica']}")
    print("-" * 50)


def parte_1_interativa(db_cursos: Dict) -> Tuple[List[Dict], int, int, int]:
    """
    Executa a parte interativa do programa.
    O usuário define o orçamento e monta seu portfólio manualmente.
    """
    print("\n--- PARTE 1: Construtor de Portfólio Interativo ---")
    print("Vamos construir seu portfólio para a Global Solution.")

    # 1. Coletar Orçamento
    capacidade_total = 0
    while capacidade_total <= 0:
        try:
            capacidade_total = int(input("\nQual é o seu ORÇAMENTO (Capacidade) total? (ex: 400): "))
            if capacidade_total <= 0: print("Por favor, insira um valor positivo.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

    # 2. Loop de Seleção Manual
    portfolio_usuario = []
    custo_atual = 0

    while True:
        _mostrar_lista_interativa(db_cursos, portfolio_usuario)
        print("\n--- Seu Status Atual ---")
        print(f"  Orçamento Restante: {capacidade_total - custo_atual} / {capacidade_total}")
        print(f"  Cursos no Portfólio: {len(portfolio_usuario)}")
        print("\nDigite o ID do curso para analisar ou 'f' para FINALIZAR.")

        escolha_id = input("Sua escolha: ").strip().lower()

        if escolha_id == 'f':
            break

        if escolha_id not in db_cursos:
            print("ERRO: ID inválido. Tente novamente.")
            time.sleep(1)
            continue

        curso_selecionado = db_cursos[escolha_id]

        # Verificar se já está no portfólio
        if any(c['nome'] == curso_selecionado['nome'] for c in portfolio_usuario):
            print(f"AVISO: O curso '{curso_selecionado['nome']}' já está no seu portfólio.")
            time.sleep(1)
            continue

        _exibir_detalhes_curso(curso_selecionado)

        # Verificar se cabe no orçamento
        if custo_atual + curso_selecionado['custo'] > capacidade_total:
            print(f"ATENÇÃO: Este curso (Custo: {curso_selecionado['custo']}) não cabe no seu orçamento restante!")
            print("Você não pode adicioná-lo.")
            input("Pressione Enter para continuar...")
            continue

        # Confirmação
        confirmar = input(f"Deseja CADASTRAR '{curso_selecionado['nome']}'? (s/n): ").strip().lower()
        if confirmar == 's':
            portfolio_usuario.append(curso_selecionado)
            custo_atual += curso_selecionado['custo']
            print(f"✅ SUCESSO! '{curso_selecionado['nome']}' foi cadastrado.")
            time.sleep(1)
        else:
            print("OK. Curso não cadastrado.")
            time.sleep(1)

    # Calcular totais do usuário
    impacto_total_usuario = sum(c['impacto'] for c in portfolio_usuario)
    custo_total_usuario = sum(c['custo'] for c in portfolio_usuario)

    print("\n--- Portfólio Manual Finalizado ---")
    print(f"Você selecionou {len(portfolio_usuario)} cursos.")
    print(f"Custo Total: {custo_total_usuario}")
    print(f"Impacto Total: {impacto_total_usuario}")

    return portfolio_usuario, custo_total_usuario, impacto_total_usuario, capacidade_total


# --- FUNÇÕES DA PARTE 2: REQUISITOS ACADÊMICOS (DP) ---

# REQUISITO 2: Estrutura de Ordenação (Merge Sort)
def merge_sort(items: List[Tuple]) -> List[Tuple]:
    """ REQUISITO 2: Implementação recursiva do Merge Sort. """
    if len(items) <= 1: return items
    mid = len(items) // 2
    left_half = merge_sort(items[:mid])
    right_half = merge_sort(items[mid:])
    return _merge(left_half, right_half)


def _merge(left: List[Tuple], right: List[Tuple]) -> List[Tuple]:
    """ Função auxiliar do Merge Sort. """
    resultado = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][2] >= right[j][2]:  # [2] é o impacto
            resultado.append(left[i])
            i += 1
        else:
            resultado.append(right[j])
            j += 1
    resultado.extend(left[i:])
    resultado.extend(right[j:])
    return resultado


# REQUISITO 3 e 4: Solução da Mochila (Recursão e Memoização)
MemoType = Dict[Tuple[int, int], Tuple[int, List[str]]]


def otimizar_portfolio_cursos(
        cursos: List[Tuple[str, int, int]],
        capacidade: int,
        n: int,
        memo: MemoType
) -> Tuple[int, List[str]]:
    """
    REQUISITO 4: Uso da ideia da mochila (0/1 Knapsack Problem).
    REQUISITO 3: Resolvido usando RECURSÃO com MEMOIZAÇÃO (Prog. Dinâmica).
    """
    if n == 0 or capacidade == 0: return (0, [])
    estado = (n, capacidade)
    if estado in memo: return memo[estado]

    nome_curso, custo_curso, impacto_curso = cursos[n - 1]

    if custo_curso > capacidade:
        resultado = otimizar_portfolio_cursos(cursos, capacidade, n - 1, memo)
    else:
        impacto_sem, cursos_sem = otimizar_portfolio_cursos(cursos, capacidade, n - 1, memo)
        impacto_com_base, cursos_com_base = otimizar_portfolio_cursos(
            cursos, capacidade - custo_curso, n - 1, memo
        )
        impacto_com = impacto_curso + impacto_com_base
        cursos_com = cursos_com_base + [nome_curso]

        if impacto_com > impacto_sem:
            resultado = (impacto_com, cursos_com)
        else:
            resultado = (impacto_sem, cursos_sem)

    memo[estado] = resultado
    return resultado


def parte_2_otimizador_dp(db_cursos: Dict, capacidade_total: int) -> Tuple[List[Dict], int, int]:
    """
    Executa a parte acadêmica do programa.
    Usa os 5 requisitos para encontrar a solução ótima.
    """
    print("\n\n--- PARTE 2: Otimizador com Programação Dinâmica ---")
    print("Agora, vamos rodar o otimizador para ver o que a IA faria...")

    # REQUISITO 1: Apresentação da Formulação do Problema
    print("\n--- REQUISITO 1: Formulação do Problema (Mochila) ---")
    print(f"  [ENTRADA]: {len(db_cursos)} cursos (custo, impacto) e Orçamento de {capacidade_total}.")
    print("  [OBJETIVO]: Maximizar o Impacto total sem exceder o orçamento.")
    print("  [SAÍDA]: O portfólio ótimo e o impacto máximo.")

    # Preparar dados para os algoritmos
    # (nome, custo, impacto)
    lista_de_cursos_tuplas = [
        (v['nome'], v['custo'], v['impacto']) for v in db_cursos.values()
    ]

    # REQUISITO 2: Estrutura para Ordenação (Merge Sort)
    print(f"\n--- REQUISITO 2: Ordenando dados com Merge Sort (Recursivo)... ---")
    # Embora a DP não precise de ordenação, executamos para cumprir o requisito
    # e podemos usar a lista ordenada para a DP (não afeta o resultado).
    cursos_ordenados = merge_sort(lista_de_cursos_tuplas)
    print("Ordenação concluída.")

    # REQUISITO 3 e 4: Solução da Mochila
    print(f"\n--- REQ 3 & 4: Resolvendo com Mochila (Recursão + Memoização)... ---")
    memo = {}
    n = len(cursos_ordenados)

    impacto_maximo, cursos_selecionados_nomes = otimizar_portfolio_cursos(
        cursos_ordenados,
        capacidade_total,
        n,
        memo
    )
    print("Otimização concluída.")

    # Preparar resultados
    portfolio_otimo = []
    custo_total_otimo = 0
    for nome in cursos_selecionados_nomes:
        for curso_dict in db_cursos.values():
            if curso_dict['nome'] == nome:
                portfolio_otimo.append(curso_dict)
                custo_total_otimo += curso_dict['custo']
                break

    return portfolio_otimo, custo_total_otimo, impacto_maximo


# --- FUNÇÃO DA PARTE 3: RELATÓRIO FINAL ---

def parte_3_relatorio_comparativo(
        portfolio_usuario, custo_usuario, impacto_usuario,
        portfolio_otimo, custo_otimo, impacto_otimo,
        capacidade_total
):
    """
    REQUISITO 5: Estrutura de Saída - Apresentação de Resultados.
    Compara os resultados do usuário com os resultados da IA.
    """
    print("\n\n" + "=" * 70)
    print("      RELATÓRIO COMPARATIVO FINAL - Global Solution")
    print(f"      Orçamento Total Utilizado: {capacidade_total}")
    print("=" * 70)

    # --- Coluna 1: Portfólio do Usuário ---
    print("\n--- 1. SEU PORTFÓLIO (Seleção Manual) ---")
    if not portfolio_usuario:
        print("Você não selecionou nenhum curso.")
    else:
        df_usuario = pd.DataFrame(portfolio_usuario).set_index('nome')
        print(df_usuario[['custo', 'impacto']])

    print(f"\n  Custo Total (Manual): {custo_usuario}")
    print(f"  Impacto Total (Manual): {impacto_usuario}")
    print("-" * 35)

    # --- Coluna 2: Portfólio Otimizado ---
    print("\n--- 2. PORTFÓLIO OTIMIZADO (Programação Dinâmica) ---")
    if not portfolio_otimo:
        print("O algoritmo não selecionou nenhum curso.")
    else:
        df_otimo = pd.DataFrame(portfolio_otimo).set_index('nome')
        # Ordenando por impacto para melhor visualização
        print(df_otimo[['custo', 'impacto']].sort_values(by='impacto', ascending=False))

    print(f"\n  Custo Total (Otimizado): {custo_otimo}")
    print(f"  Impacto Total (Otimizado): {impacto_otimo}")
    print("-" * 35)

    # --- Conclusão ---
    print("\n--- CONCLUSÃO ---")
    diferenca = impacto_otimo - impacto_usuario
    if diferenca > 0:
        print(f"✅ O Otimizador de Programação Dinâmica alcançou um")
        print(f"   IMPACTO {diferenca} PONTOS MAIOR que a seleção manual.")
    elif diferenca == 0:
        print("Parabéns! Sua seleção manual foi IGUAL à seleção ótima!")
    else:
        print("IMPOSSÍVEL - Erro de lógica. O otimizador deve sempre ser >= manual.")

    print("\nIsso demonstra como a Programação Dinâmica (requisito da disciplina)")
    print("pode encontrar a solução perfeita para problemas de otimização.")


def main():
    """
    Orquestra as 3 partes do programa.
    """
    # Carrega os dados
    db_cursos = criar_banco_de_cursos()

    # PARTE 1: Interativa
    (portfolio_usuario,
     custo_usuario,
     impacto_usuario,
     capacidade_total) = parte_1_interativa(db_cursos)

    # PARTE 2: Acadêmica (DP)
    (portfolio_otimo,
     custo_otimo,
     impacto_otimo) = parte_2_otimizador_dp(db_cursos, capacidade_total)

    # PARTE 3: Relatório (Req 5)
    parte_3_relatorio_comparativo(
        portfolio_usuario, custo_usuario, impacto_usuario,
        portfolio_otimo, custo_otimo, impacto_otimo,
        capacidade_total
    )


if __name__ == "__main__":
    main()