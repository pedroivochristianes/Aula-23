import pandas as pd
from scipy.stats import skew

df = pd.read_csv('Vendas_empresas.csv')

print(df)

assimetria_coluna = df["Salario"].skew()  # Calcula o coeficiente de assimetria da coluna "Salario" - Simétrica 
print("Coluna Salário", assimetria_coluna)

assimetria_coluna_idade = df["Idade"].skew() # Calcula o coeficiente de assimetria da coluna "Idade" - Assimetria positiva 
print("Coluna Idade", assimetria_coluna_idade)

assimetria_coluna_vendas_mes = df["Vendas_Mes"].skew() # Calcula o coeficiente de assimetria da coluna "Vendas_Mes" - Assimetria positiva 
print("Coluna Vendas Mês", assimetria_coluna_vendas_mes)


valor_curtose = df["Salario"].kurtosis()
print("Valor curtose Salário", valor_curtose)

valor_curtose_idade = df["Idade"].kurtosis()
print("Valor curtose Idade", valor_curtose_idade)

valor_curtose_vendas_mes = df["Vendas_Mes"].kurtosis()
print("Valor curtose Vendas Mês", valor_curtose_vendas_mes)