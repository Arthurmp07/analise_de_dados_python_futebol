import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import tkinter as tk
from tkinter import ttk

# --- DADOS DE GOLS E ASSISTÊNCIAS --- 
gols = {
    "Cristiano Ronaldo": [49, 44, 46, 32, 54, 48],
    "Messi": [50, 27, 43, 35, 28, 47],
    "Neymar": [29, 23, 17, 19, 13, 10],
    "Mbappé": [44, 40, 52, 56, 46, 39],
    "Haaland": [41, 41, 42, 49, 50, 31],
}

assistencias = {
    "Cristiano Ronaldo": [7, 7, 7, 5, 14, 11],
    "Messi": [18, 10, 19, 30, 12, 19],
    "Neymar": [15, 12, 10, 17, 10, 8],
    "Mbappé": [21, 14, 26, 17, 16, 12],
    "Haaland": [8, 8, 5, 8, 9, 7],
}

clubes = {
    "Cristiano Ronaldo": ["Juventus", "Juventus", "Juventus/Man Utd", "Man Utd", "Al-Nassr", "Al-Nassr"],
    "Messi": ["Barcelona", "Barcelona", "Barcelona/PSG", "PSG", "PSG/Inter Miami", "Inter Miami"],
    "Neymar": ["PSG", "PSG", "PSG", "PSG", "PSG/Al-Hilal", "Al-Hilal"],
    "Mbappé": ["PSG", "PSG", "PSG", "PSG", "PSG", "Real Madrid"],
    "Haaland": ["RB Salzburg/Dortmund", "Dortmund", "Dortmund", "Dortmund/Man City", "Man City", "Man City"],
}

anos = [2019, 2020, 2021, 2022, 2023, 2024]

# --- 1. CRIA TABELA COMPLETA ---
dados_analiticos = []
for jogador in gols:
    for i, ano in enumerate(anos):
        dados_analiticos.append({
            "Jogador": jogador,
            "Ano": ano,
            "Gols": gols[jogador][i],
            "Assistências": assistencias[jogador][i],
            "Clube": clubes[jogador][i]
        })

df = pd.DataFrame(dados_analiticos)

# --- 2. INTERFACE GRÁFICA PARA EXIBIR A TABELA ---
def mostrar_tabela():
    janela = tk.Tk()
    janela.title("Tabela Analítica de Jogadores (2019–2024)")
    janela.geometry("900x500")

    frame = ttk.Frame(janela)
    frame.pack(fill="both", expand=True)

    tabela = ttk.Treeview(frame, columns=list(df.columns), show="headings")
    tabela.pack(fill="both", expand=True)

    # Definição de colunas
    for col in df.columns:
        tabela.heading(col, text=col)
        tabela.column(col, width=150)

    # Inserir dados
    for _, row in df.iterrows():
        tabela.insert("", "end", values=list(row))

    janela.mainloop()

# Chama a janela da tabela
mostrar_tabela()

# --- 3. GRÁFICO ANIMADO ---
fig, ax = plt.subplots(figsize=(12, 6))

linhas = {}
for jogador in gols:
    linhas[jogador], = ax.plot([], [], marker="o", label=jogador)

ax.set_xlim(anos[0], anos[-1])
ax.set_ylim(0, max(max(v) for v in gols.values()) + 10)

ax.set_title("Comparação de Gols Totais por Ano (2019–2024)")
ax.set_xlabel("Ano")
ax.set_ylabel("Gols")
ax.grid(True)
ax.legend()

# FUNÇÃO DE ANIMAÇÃO
def animar(frame):
    for jogador, linha in linhas.items():
        x = anos[:frame+1]
        y = gols[jogador][:frame+1]
        linha.set_data(x, y)
    return linhas.values()

anim = FuncAnimation(fig, animar, frames=len(anos), interval=900, repeat=False)

plt.tight_layout()
plt.show()
