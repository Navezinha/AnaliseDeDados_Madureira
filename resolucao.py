import pandas as pd
#dataFrames: Lendo planilhas excel

df = pd.read_excel('base_invest.xlsx') #Lê a planilha Excel da pasta
print(df.head()) #Exibe as 5 primeiras linhas

df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')
df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

print(df_transacoes.head())
print(df_ativo.head()) 

#Perguntas para análise:
#Quais são os máximos e mínimos de operação de compra e venda das transações
#Qual CNPJ tem ativo de maior valor?
#Qual valor total em transações de cada participante?

#1 filtrar o dataframe pela 'operação'
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

#2 encontrar o preço máximo e mínimo em cada operação
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()

print("\nResposta da pergunta 2\n")
print(max_compra_preco)
print(min_compra_preco)
print(f"{max_venda_preco:.2f}")
print(f"{min_venda_preco:.2f}")

#3 calcular o valor de cada transação(Quantidade * preço)
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

#Agrupar por 'id_ativo' e somar o 'valor_total'
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

#Encontrar o 'id_ativo' com o maior valor total utiizando (.idmax())
id_ativo_maior_valor = valor_por_ativo.idxmax()
print(f"\nO id ativo com maior valor é: {id_ativo_maior_valor:.2f}\n")

#4 Qual CNPJ tem ativo de maior valor?
#filtrar df_ativo pelo id campeao 
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]

print(f"\nO CNPJ para o ativo com o maior valor é: {cnpj_maior_valor:.2f}\n")

#use .groupby() em 'id_participante' e depois .sum() na coluna 'valor_total':
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
print(f"\nO valor máximo de cada participante é: {valor_por_participante}")
