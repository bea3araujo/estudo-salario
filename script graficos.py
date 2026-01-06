# -*- coding: utf-8 -*-
"""
Editor Spyder

Este é um arquivo de script temporário.
"""

import pandas as pd
import pingouin as pg
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import plotly.express as px
import plotly as pio
import seaborn as sns
import sympy as sy
import scipy as sp
import numpy as np

#%% subindo e tratando a base

salario= pd.read_csv("D:/DATA SCIENCE/EXERCÍCIOS/salario/Salary.csv")

print(salario.head(5))
print(salario.info())
print(salario.shape)

salario.describe()

#%% data visualization


plt.figure(figsize=(15,9), dpi = 600)
ax1 = sns.barplot(data=salario, x='YearsExperience', y='Salary',palette='rocket')
for container in ax1.containers: ax1.bar_label(container, fmt='%.2f')
plt.title("salario x anos de experiência",fontsize=20)
plt.show()

#melhorando a visualização
plt.figure(figsize=(15,9), dpi=600)
ax1 = sns.barplot(data=salario, x='YearsExperience', y='Salary', palette='viridis')
# Remova ou comente esta linha para não mostrar valores:
# for container in ax1.containers: ax1.bar_label(container, fmt='%.2f')
plt.title("Salário x Anos de Experiência", fontsize=20)
plt.xlabel('Anos de Experiência', fontsize=14)
plt.ylabel('Salário', fontsize=14)
plt.xticks(rotation=45 if len(salario['YearsExperience'].unique()) > 10 else 0)
plt.tight_layout()
plt.show()

#histograma
plt.figure(figsize=(15,9), dpi = 600)
sns.histplot(data=salario, x="YearsExperience", bins=13, palette='bright')
plt.xlabel('Anos de experiência',fontsize=15)
plt.ylabel('frequência',fontsize=15)
plt.xticks(fontsize=14)
plt.yticks(fontsize=14)
plt.show()

#scatterplot
plt.figure(figsize=(15,9), dpi = 600)
sns.scatterplot(data=salario, x="Salary", y="YearsExperience")
plt.title("Indicador de salário x experiência",fontsize=20)
plt.show()

# adicionando mais uma variavel que será indicada pela cor dos pontos ("hue")
print(salario['Salary'].mean()) #média salarial
salario.loc[salario['Salary']<83945.6, "média_salarial"] = "Abaixo"
salario.loc[salario['Salary']>= 83945.6, "média_salarial"] = "Acima"

plt.figure(figsize=(15,9), dpi = 600)
sns.scatterplot(data=salario, x="Salary", y="YearsExperience", hue="média_salarial")
plt.title("Indicador de salário x experiência",fontsize=20)
plt.show()

# adicionando mais uma variavel que será indicada pelo tipo dos pontos ("style")
print(salario['YearsExperience'].mean()) #média experiência
salario.loc[salario['YearsExperience']< 6.3, "media_xp"] = "Abaixo"
salario.loc[salario['YearsExperience']>= 6.3, "media_xp"] = "Acima"

plt.figure(figsize=(15,9), dpi = 600)
sns.scatterplot(data=salario, x="Salary", y="YearsExperience", hue="média_salarial", style='media_xp')
plt.title("Indicador de salário x experiência",fontsize=20)
plt.show()

plt.figure(figsize=(15,9), dpi = 600)
sns.regplot(data=salario, x="Salary", y="YearsExperience", ci=None) #adicionando o ajuste linear
sns.scatterplot(data=salario, x="Salary", y="YearsExperience", hue="média_salarial", style='media_xp')
plt.title("Relação entre salário e anos de experiência",fontsize=20)
plt.xlabel('Salario',fontsize=15)
plt.ylabel('Experiência',fontsize=15)
plt.xticks(fontsize=14)
plt.yticks(fontsize=14)
plt.show()

#grafico de calor

fig_line = px.line(salario, 
                   x='YearsExperience', 
                   y='Salary', 
                   markers=True, 
                   title='experiência x salário',
                   labels={"YearsExperience": "Anos de Experiência",
                           "Salary": "Salário",})

fig_line.show()

# Salvando a figura

fig_line.write_html('D:/DATA SCIENCE/EXERCÍCIOS/salario/grafico_linhas.html')

#Gráficos Boxplot
plt.figure(figsize=(15,9), dpi = 600)
sns.boxplot(data=salario, y='Salary', width = 0.5, color = "purple")
plt.xlabel('salarios',fontsize=15)
plt.ylabel('valores',fontsize=15)
plt.show()

plt.figure(figsize=(15,9), dpi = 600)
sns.boxplot(data=salario, y='YearsExperience', width = 0.5, color = "orange")
plt.xlabel('experiência',fontsize=15)
plt.ylabel('anos',fontsize=15)
plt.show()

#boxplot iterativo (REVISAR)
fig_box = pio.box(salario,
                 width = 900)
fig_box.update_layout(title='BOXPLOT',
                      xaxis_title='salario',
                      yaxis_title='Valores',
                      plot_bgcolor='lightblue')
fig_box.show()

# Salvando a figura

fig_box.write_html('D:/DATA SCIENCE/EXERCÍCIOS/salario/grafico_boxplot.html')

#Pairplot 

sns.set(rc={"figure.dpi":600})
sns.pairplot(data= salario)
plt.show()
