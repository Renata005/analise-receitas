
# ANÁLISE DE RECEITAS 

import pandas as pd
import matplotlib.pyplot as plt

# Criando dataset
dados = {
    "Nome": [
        "Bolo de Cenoura", "Pão Caseiro", "Brigadeiro", "Panqueca Americana",
        "Pudim", "Torta de Frango", "Brownie", "Arroz Doce"
    ],
    "Nota": [4.8, 4.6, 4.9, 4.4, 4.7, 4.3, 4.8, 4.2],
    "QuantidadeAvaliacoes": [245, 198, 326, 103, 187, 92, 270, 76],
    "TempoPreparoMin": [50, 120, 15, 25, 90, 70, 40, 30]
}

df = pd.DataFrame(dados)

# Mostrar tabela
print("📋 BASE DE DADOS:")
display(df)

# Estatísticas gerais
print("\n📊 ESTATÍSTICAS GERAIS:\n")
display(df.describe())

# Gráfico 1 - Popularidade por avaliações
plt.figure(figsize=(9,4))
plt.bar(df["Nome"], df["QuantidadeAvaliacoes"], color="#a259ff")
plt.title("Receitas Mais Populares (por Nº de Avaliações)")
plt.ylabel("Quantidade de Avaliações")
plt.xticks(rotation=30)
plt.show()

# Gráfico 2 - Notas
plt.figure(figsize=(9,4))
plt.bar(df["Nome"], df["Nota"], color="#8b45d6")
plt.title("Notas das Receitas")
plt.ylabel("Nota (0 a 5)")
plt.xticks(rotation=30)
plt.show()

# Cálculo de custo-benefício (nota / tempo)
df["CustoBeneficio"] = df["Nota"] / df["TempoPreparoMin"]

melhor = df.loc[df["CustoBeneficio"].idxmax()]

print("\n🥇 MELHOR CUSTO-BENEFÍCIO:")
print(f"{melhor['Nome']} | índice: {round(melhor['CustoBeneficio'], 4)}")

# Mostrar dataframe final
print("\n📌 Tabela com custo-benefício:")
display(df)
