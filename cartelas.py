import random
from jinja2 import Environment
from weasyprint import HTML

# --- CONFIGURAÇÕES ---
TITULO = "NATAL DA FAMÍLIA"
PREMIO = "UMA AIRFRYER"
REGRAS = "Regras: Ganha quem completar Linha, Coluna ou Diagonal. O centro é livre."
QTD_CARTELAS = 40  # Quantidade de cartelas a gerar

html_template_string = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Rye&family=Young+Serif&display=swap" rel="stylesheet">
    
    <style>
        @page {
            size: A4 portrait;
            margin: 10mm;
        }
        
        body {
            font-family: 'Young Serif', serif;
            margin: 0;
            padding: 0;
            background-color: white;
        }

        .page-container {
            width: 100%;
            height: 270mm;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-content: space-between;
        }

        .cartela-box {
            width: 48%;
            height: 48%;
            border: 2px dashed #ccc; /* Linha de corte um pouco mais visível */
            box-sizing: border-box;
            padding: 5mm;
            border-radius: 8px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            position: relative;
        }

        /* TÍTULO EM UMA LINHA SÓ */
        .header-title {
            font-family: 'Rye', serif;
            color: #c41e3a; /* Vermelho Natal */
            font-size: 20px; 
            line-height: 1.2;
            margin-bottom: 5px;
            text-align: center;
            width: 100%;
            white-space: nowrap; /* Tenta não quebrar linha */
            overflow: hidden;    /* Segurança se o nome for muito grande */
        }

        table {
            width: 100%;
            table-layout: fixed;
            border-collapse: collapse;
            margin-bottom: 5px;
        }

        thead td {
            background-color: #228b22; /* Verde no cabeçalho agora */
            color: white;
            font-family: 'Rye', serif;
            height: 22px;
            font-size: 14px;
            border: 1px solid #228b22;
        }

        td {
            width: 20%;
            height: 17mm; /* Ajuste fino na altura */
            border: 1px solid #c41e3a; /* Linhas vermelhas */
            font-size: 22px;
            color: #333;
            text-align: center;
            vertical-align: middle;
            line-height: 1;
        }

        .center-cell { padding: 0; }
        .center-label {
            display: block;
            font-size: 5px;
            color: #228b22;
            font-weight: bold;
            text-transform: uppercase;
            margin-top: -2px;
        }

        .footer-prize {
            background-color: #c41e3a;
            color: white;
            font-family: sans-serif;
            font-weight: bold;
            font-size: 10px;
            padding: 4px 12px;
            border-radius: 15px;
            margin-top: 5px;
            margin-bottom: 2px;
        }

        /* INSTRUÇÕES PEQUENAS NO RODAPÉ */
        .rules-text {
            font-family: sans-serif;
            font-size: 6px;
            color: #777;
            text-align: center;
            margin-top: auto; /* Empurra para o fundo da caixa */
            font-style: italic;
            width: 90%;
        }

        .cartela-id {
            position: absolute;
            bottom: 3px;
            right: 5px;
            font-size: 6px;
            color: #aaa;
            font-family: sans-serif;
        }
        
        .page-break { page-break-after: always; }
    </style>
</head>
<body>
    
    {% for batch in lotes_cartelas %}
    <div class="page-container">
        {% for cartela in batch %}
        <div class="cartela-box">
            <div class="header-title">{{ titulo }}</div>

            <table>
                <thead>
                    <tr><td>B</td><td>I</td><td>N</td><td>G</td><td>O</td></tr>
                </thead>
                <tbody>
                {% for row in cartela.grid %}
                <tr>
                    {% for item in row %}
                        {% if item == "CENTER" %}
                            <td class="center-cell">
                                <svg width="30" height="30" viewBox="0 0 100 100" fill="none">
                                    <rect x="42" y="80" width="16" height="20" fill="#8B4513"/>
                                    <path d="M50 10 L80 40 H20 L50 10Z" fill="#228B22"/>
                                    <path d="M50 30 L85 65 H15 L50 30Z" fill="#228B22"/>
                                    <path d="M50 55 L90 85 H10 L50 55Z" fill="#228B22"/>
                                    <path d="M50 0 L53 8 L62 8 L55 14 L57 22 L50 17 L43 22 L45 14 L38 8 L47 8 L50 0Z" fill="#FFD700"/>
                                    <circle cx="40" cy="40" r="4" fill="#c41e3a"/>
                                    <circle cx="60" cy="70" r="4" fill="#c41e3a"/>
                                    <circle cx="30" cy="75" r="4" fill="#FFD700"/>
                                </svg>
                                <span class="center-label">NATAL</span>
                            </td>
                        {% else %}
                            <td>{{ item }}</td>
                        {% endif %}
                    {% endfor %}
                </tr>
                {% endfor %}
                </tbody>
            </table>

            <div class="footer-prize">PRÊMIO: {{ premio }}</div>
            <div class="rules-text">{{ regras }}</div>
            <div class="cartela-id">ID: {{ cartela.id }}</div>
        </div>
        {% endfor %}
    </div>

    {% if not loop.last %}
        <div class="page-break"></div>
    {% endif %}

    {% endfor %}

</body>
</html>
"""

# --- LÓGICA DE VALIDAÇÃO AVANÇADA ---

# Armazena todas as sequências vencedoras já geradas (Linhas, Colunas e Diagonais)
combinacoes_registradas = set()

def gerar_grid_bruto():
    col_b = random.sample(range(1, 16), 5)
    col_i = random.sample(range(16, 31), 5)
    col_n = random.sample(range(31, 46), 5)
    col_g = random.sample(range(46, 61), 5)
    col_o = random.sample(range(61, 76), 5)
    
    # Criar grid temporário (transposto para linhas)
    # A coluna N não tem o center ainda para facilitar cálculo, inserimos depois
    grid_cols = [col_b, col_i, col_n, col_g, col_o]
    
    # Montar matriz 5x5
    grid_rows = []
    for r in range(5):
        row = []
        for c in range(5):
            val = grid_cols[c][r]
            if c == 2 and r == 2:
                val = "CENTER" # Define o centro
            row.append(val)
        grid_rows.append(row)
        
    return grid_rows

def extrair_padroes_vitoria(grid):
    """
    Retorna uma lista com as 12 combinações vencedoras possíveis desta cartela:
    5 Linhas, 5 Colunas, 2 Diagonais.
    """
    padroes = []
    
    # 1. Linhas
    for row in grid:
        padroes.append(tuple(row))
        
    # 2. Colunas
    for c in range(5):
        col = tuple(grid[r][c] for r in range(5))
        padroes.append(col)
        
    # 3. Diagonais
    diag1 = tuple(grid[i][i] for i in range(5))     # Principal (\)
    diag2 = tuple(grid[i][4-i] for i in range(5))   # Secundária (/)
    padroes.append(diag1)
    padroes.append(diag2)
    
    return padroes

def obter_grid_validado_total():
    """Tenta gerar até encontrar um grid onde NENHUM padrão de vitória se repete no histórico."""
    while True:
        grid = gerar_grid_bruto()
        padroes_atuais = extrair_padroes_vitoria(grid)
        
        conflito = False
        for p in padroes_atuais:
            if p in combinacoes_registradas:
                conflito = True
                break
        
        if not conflito:
            # Grid aprovado! Registrar seus padrões para proteger futuras cartelas
            for p in padroes_atuais:
                combinacoes_registradas.add(p)
            return grid

def criar_bingo_pro():
    todas_cartelas = []
    
    print(f"Iniciando geração de {QTD_CARTELAS} cartelas únicas...")
    
    for i in range(1, QTD_CARTELAS + 1):
        grid = obter_grid_validado_total()
        todas_cartelas.append({"id": i, "grid": grid})
    
    # Agrupar lotes
    tamanho_lote = 4
    lotes = [todas_cartelas[i:i + tamanho_lote] for i in range(0, len(todas_cartelas), tamanho_lote)]

    env = Environment()
    template = env.from_string(html_template_string)
    
    html_out = template.render(
        lotes_cartelas=lotes, 
        titulo=TITULO,
        premio=PREMIO,
        regras=REGRAS
    )
    
    nome_arq = "Bingo_Natal_Familia_Final.pdf"
    HTML(string=html_out).write_pdf(nome_arq)
    print("-" * 30)
    print(f"Sucesso! PDF: {nome_arq}")
    print(f"Combinações únicas protegidas: {len(combinacoes_registradas)}")
    print("-" * 30)

if __name__ == "__main__":
    criar_bingo_pro()