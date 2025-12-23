import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Importar os dados
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Criar o Scatter Plot
    x_axis = df['Year']
    y_axis = df['CSIRO Adjusted Sea Level']
    plt.figure(figsize=(12, 6))
    
    # Corrigido de 'aplha' para 'alpha'
    plt.scatter(x_axis, y_axis, label='Data', alpha=0.5)

    # --- PRIMEIRA LINHA DE REGRESSÃO (1880-2050) ---
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = pd.Series(range(df['Year'].min(), 2051))
    line_all = res.slope * years_all + res.intercept
    plt.plot(years_all, line_all, 'r', label='Best Fit Line (1880-2050)')

    # --- SEGUNDA LINHA DE REGRESSÃO (2000-2050) ---
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    line_recent = res_recent.slope * years_recent + res_recent.intercept
    plt.plot(years_recent, line_recent, 'green', label='Best Fit Line (2000-2050)')

    # --- TÍTULOS E LABELS ---
    plt.title("Rise in Sea Level")
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.legend()

    # 3. Salvar e retornar usando o método solicitado
    plt.savefig('sea_level_plot.png')
    return plt.gca()