
import pandas as pd 
from scipy.stats import skew 

df = pd.read_csv('vendas_dataorganized.csv')
print(df)

# 3 variáveis quantitativas. vendas_diarias, itens_vendidos e custo_operacional

# Informações da coluna vendas dirárias 
media_vendas_diarias = df["vendas_diarias"].mean()  # média
mediana_vendas_diarias = df["vendas_diarias"].median()  # mediana
curtose_vendas_diarias = df['vendas_diarias'].kurtosis()  # curtose 
assimetria_vendas_diarias = df['vendas_diarias'].skew()  # assimetria 
variancia_vendas_diarias = df['vendas_diarias'].var(ddof=1)  # variância
distancia_vendas_diarias = variancia_vendas_diarias / (media_vendas_diarias ** 2)  # distância
print(f"Coluna vendas diárias. \n Media: {media_vendas_diarias }\n Mediana: {mediana_vendas_diarias}\n Curtose: {curtose_vendas_diarias}\n Assimetria: {assimetria_vendas_diarias}\n Distância: {distancia_vendas_diarias}")


# Informações da coluna itens vendidos  
media_itens_vendidos = df["itens_vendidos"].mean()
mediana_itens_vendidos = df["itens_vendidos"].median()
curtose_itens_vendidos = df['itens_vendidos'].kurtosis()
assimetria_itens_vendidos = df['itens_vendidos'].skew()
variancia_itens_vendidos = df['itens_vendidos'].var(ddof=1)
distancia_itens_vendidos = variancia_itens_vendidos / (media_itens_vendidos ** 2)
print(f"Coluna itens vendidos. \n Media: {media_itens_vendidos}\n Mediana: {mediana_itens_vendidos}\n Curtose: {curtose_itens_vendidos}\n Assimetria: {assimetria_itens_vendidos}\n Distância: {distancia_itens_vendidos}")

# Informações da coluna custo operacional 
media_custo_operacional = df["custo_operacional"].mean()
mediana_custo_operacional = df["custo_operacional"].median()
curtose_custo_operacional = df['custo_operacional'].kurtosis()
assimetria_custo_operacional = df['custo_operacional'].skew()
variancia_custo_operacional = df['custo_operacional'].var(ddof=1)
distancia_custo_operacional = variancia_custo_operacional / (media_custo_operacional ** 2)
print(f"Coluna custo operacional. \n Media: {media_custo_operacional}\n Mediana: {mediana_custo_operacional}\n Curtose: {curtose_custo_operacional}\n Assimetria: {assimetria_custo_operacional}\n Distância: {distancia_custo_operacional}")

