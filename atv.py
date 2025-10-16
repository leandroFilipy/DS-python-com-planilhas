import pandas as pd

vendas_diarias = [100,290,2,1000,410,220,70]

maiorVenda = max(vendas_diarias)
menorVenda = min(vendas_diarias)
numeroDeVendas = len(vendas_diarias)
valorArrecadado = sum(vendas_diarias)
valorMedioArrecadado = valorArrecadado / numeroDeVendas
vendasOrdenadasCrescente = sorted(vendas_diarias)
vendasOrdenadasDecrescentemente = sorted(vendas_diarias, reverse=True)
valorMedioArrecadado = 275.375
boasVendas = []
vendas_por_dia = {
    "Segunda-feira": 100,
    "Terça-feira": 290,
    "Quarta-feira": 2,
    "Quinta-feira": 1000,
    "Sexta-feira": 410,
    "Sabado": 220,
    "Domingo": 70
}


print(f"A venda de maior valor das vendas foi {maiorVenda} ")
print(f"A venda de menor valor das vendas foi {menorVenda} ")
print(f"O número de vendas que houve foi {numeroDeVendas} ")
print(f"O valor arrecadado nesse dia foi R$ {valorArrecadado} reais")
print("")
print(f"A média de vendas desse dia é {valorMedioArrecadado}")
print(f"A ordem das vendas organizado Crescentemente é {vendasOrdenadasCrescente}")
print(f"A ordem das vendas organizado Decrescentemente é {vendasOrdenadasDecrescentemente}")
print("")

for venda in vendas_diarias:
    if venda > valorMedioArrecadado:
        boasVendas.append(venda)

print(f"As vendas que ultrapassaram a média foram {boasVendas}")
print(f"A venda realizada no seguinte dia foi R$ {vendas_por_dia['Quinta-feira']} reais")

for dia in vendas_por_dia:
    print(f"O valor de venda do dia {dia} foi R$ {vendas_por_dia[dia]}")


dados_para_df = {
    'Vendas': [100, 290, 2, 1000, 410, 220, 70] 
}


df_vendas = pd.DataFrame(dados_para_df)

print(df_vendas)
print(df_vendas.head(3))
print(df_vendas.describe())
print("")

nomeUsuario = input("Insira seu nome")
idadeUsuario = input("Insira sua idade")

novosDados = [nomeUsuario, idadeUsuario]pip install gspread