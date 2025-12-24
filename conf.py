import random
import matplotlib.pyplot as plt
from jinja2 import Environment
from weasyprint import HTML

# --- CONFIGURAÇÕES ---
TITULO = "NATAL DA FAMÍLIA"
PREMIO = "UMA AIRFRYER"
REGRAS = "Regras: Linha, Coluna ou Diagonal. O centro é livre."
QTD_CARTELAS = 20  # Total de cartelas para gerar

# --- HTML E CSS ---
html_template_string = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <link href="https://fonts.googleapis.com/css2?family=Rye&family=Young+Serif&display=swap" rel="stylesheet">
    <style>
        @page { size: A4 portrait; margin: 10mm; }
        
        body { 
            font-family: 'Young Serif', serif; 
            margin: 0; padding: 0; 
            background-color: white; 
        }

        /* --- ESTILOS DAS CARTELAS --- */
        .page-container {
            width: 100%; height: 270mm;
            display: flex; flex-wrap: wrap;
            justify-content: space-between; align-content: space-between;
        }

        .cartela-box {
            width: 48%; height: 48%;
            border: 2px dashed #bbb; /* Linha de corte discreta */
            box-sizing: border-box; padding: 5mm;
            border-radius: 8px;
            display: flex; flex-direction: column;
            align-items: center; justify-content: flex-start;
            position: relative;
        }

        .header-title {
            font-family: 'Rye', serif; color: #c41e3a; font-size: 20px; 
            margin-bottom: 5px; text-align: center; width: 100%; white-space: nowrap;
        }

        table { width: 100%; table-layout: fixed; border-collapse: collapse; margin-bottom: 5px; }
        
        thead td {
            background-color: #2e8b57; color: white; font-family: 'Rye', serif;
            height: 22px; font-size: 14px; border: 1px solid #2e8b57;
        }

        td {
            width: 20%; height: 17mm; border: 1px solid #c41e3a;
            font-size: 22px; color: #333; text-align: center; vertical-align: middle; line-height: 1;
        }

        .center-cell { padding: 0; position: relative; }
        
        .center-label {
            display: block; font-size: 5px; color: #2e8b57; font-weight: bold;
            text-transform: uppercase; position: absolute; bottom: 2px; width: 100%; text-align: center;
        }

        .footer-prize {
            background-color: #c41e3a; color: white; font-family: sans-serif;
            font-weight: bold; font-size: 10px; padding: 4px 12px; border-radius: 15px; margin-top: 5px;
        }

        .rules-text {
            font-family: sans-serif; font-size: 6px; color: #777; text-align: center;
            margin-top: auto; font-style: italic; width: 90%;
        }

        .cartela-id {
            position: absolute; bottom: 3px; right: 5px; font-size: 6px; color: #aaa; font-family: sans-serif;
        }
        
        .page-break { page-break-after: always; }

        /* --- ESTILOS DA FOLHA DE CONFERÊNCIA (FINAL) --- */
        .master-page {
            font-family: sans-serif;
        }
        .master-title {
            text-align: center; font-size: 24px; color: #333; margin-bottom: 20px;
            text-transform: uppercase; border-bottom: 2px solid #333; padding-bottom: 10px;
        }
        .master-table {
            width: 100%; border-collapse: collapse; font-size: 12px;
        }
        .master-table th {
            background-color: #333; color: white; padding: 8px; text-align: left;
        }
        .master-table td {
            border-bottom: 1px solid #ddd; padding: 6px; color: #333;
        }
        .master-row:nth-child(even) { background-color: #f9f9f9; }
        
        .nums-list { letter-spacing: 1px; }
    </style>
</head>
<body>
    
    <!-- PÁGINAS DAS CARTELAS -->
    {% for batch in lotes_cartelas %}
    <div class="page-container">
        {% for cartela in batch %}
        <div class="cartela-box">
            <div class="header-title">{{ titulo }}</div>

            <table>
                <thead><tr><td>B</td><td>I</td><td>N</td><td>G</td><td>O</td></tr></thead>
                <tbody>
                {% for row in cartela.grid %}
                <tr>
                    {% for item in row %}
                        {% if item == "CENTER" %}
                            <td class="center-cell">
                                <!-- ÁRVORE ORIGINAL (SEM GUIRLANDA) -->
                                <svg width="40" height="40" viewBox="0 0 100 100" fill="none">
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
                        {% else %}<td>{{ item }}</td>{% endif %}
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
    <div class="page-break"></div>
    {% endfor %}

    <!-- PÁGINA DE CONFERÊNCIA (MASTER SHEET) -->
    <div class="master-page">
        <div class="master-title">Folha de Conferência - Chamador</div>
        <table class="master-table">
            <thead>
                <tr>
                    <th width="10%">ID</th>
                    <th>Números da Cartela (Ordenados)</th>
                </tr>
            </thead>
            <tbody>
                {% for c in todas_cartelas %}
                <tr class="master-row">
                    <td><strong>#{{ c.id }}</strong></td>
                    <td class="nums-list">{{ c.lista_ordenada }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>

</body>
</html>
"""

# --- LÓGICA PYTHON ---
combinacoes_registradas = set()
numeros_usados_total = []

def tem_sequencia_tripla(lista_numeros):
    """Evita sequências feias tipo 1, 2, 3 na mesma coluna"""
    lista_ordenada = sorted(lista_numeros)
    for i in range(len(lista_ordenada) - 2):
        if (lista_ordenada[i] + 1 == lista_ordenada[i+1]) and \
           (lista_ordenada[i] + 2 == lista_ordenada[i+2]):
            return True
    return False

def gerar_grid_bruto():
    while True:
        col_b = random.sample(range(1, 16), 5)
        if tem_sequencia_tripla(col_b): continue
        
        col_i = random.sample(range(16, 31), 5)
        if tem_sequencia_tripla(col_i): continue
        
        col_n = random.sample(range(31, 46), 5)
        
        col_g = random.sample(range(46, 61), 5)
        if tem_sequencia_tripla(col_g): continue
        
        col_o = random.sample(range(61, 76), 5)
        if tem_sequencia_tripla(col_o): continue
        break

    grid_cols = [col_b, col_i, col_n, col_g, col_o]
    grid_rows = []
    
    numeros_da_cartela = col_b + col_i + col_n + col_g + col_o
    
    for r in range(5):
        row = []
        for c in range(5):
            val = grid_cols[c][r]
            if c == 2 and r == 2: val = "CENTER"
            row.append(val)
        grid_rows.append(row)
        
    return grid_rows, numeros_da_cartela

def extrair_padroes_vitoria(grid):
    padroes = []
    for r in range(5):
        padroes.append(tuple(grid[r])) 
        padroes.append(tuple(grid[x][r] for x in range(5)))
    padroes.append(tuple(grid[i][i] for i in range(5)))
    padroes.append(tuple(grid[i][4-i] for i in range(5)))
    return padroes

def obter_grid_validado_total():
    while True:
        grid, numeros = gerar_grid_bruto()
        padroes = extrair_padroes_vitoria(grid)
        conflito = False
        for p in padroes:
            if p in combinacoes_registradas:
                conflito = True
                break
        if not conflito:
            for p in padroes: combinacoes_registradas.add(p)
            return grid, numeros

def criar_bingo_completo():
    todas_cartelas = []
    global numeros_usados_total
    
    print(f"Gerando {QTD_CARTELAS} cartelas e folha de conferência...")
    
    for i in range(1, QTD_CARTELAS + 1):
        grid, nums = obter_grid_validado_total()
        
        # Preparar string ordenada para a folha mestra
        nums_puros = [n for n in nums if isinstance(n, int)] # Remove center se houver
        nums_puros.sort()
        # Formatar como "01, 05, 12..."
        lista_str = ", ".join([f"{n:02d}" for n in nums_puros])
        
        todas_cartelas.append({
            "id": i, 
            "grid": grid,
            "lista_ordenada": lista_str
        })
        
        # Estatística (removendo o item do index 12 que é o center da col N)
        copia_nums = list(nums)
        copia_nums.pop(12) 
        numeros_usados_total.extend(copia_nums)
    
    # Agrupar lotes de 4 para a impressão
    lotes = [todas_cartelas[i:i + 4] for i in range(0, len(todas_cartelas), 4)]

    env = Environment()
    template = env.from_string(html_template_string)
    html_out = template.render(
        lotes_cartelas=lotes,
        todas_cartelas=todas_cartelas, # Passamos a lista completa para o final
        titulo=TITULO, 
        premio=PREMIO, 
        regras=REGRAS
    )
    
    nome_arq = "Bingo_Natal_Completo.pdf"
    HTML(string=html_out).write_pdf(nome_arq)
    print(f"Sucesso! Abra: {nome_arq}")
    print("O PDF contém as cartelas e a folha de conferência no final.")
    
    # Gráfico
    plt.figure(figsize=(10, 6))
    plt.hist(numeros_usados_total, bins=range(1, 77), color='#2e8b57', edgecolor='black', alpha=0.7)
    plt.title('Uniformidade do Sorteio')
    plt.axhline(len(numeros_usados_total)/75, color='red', linestyle='dashed', label='Média')
    plt.legend()
    plt.show()

if __name__ == "__main__":
    criar_bingo_completo()