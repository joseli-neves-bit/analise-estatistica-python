def analisar_dados(dados):
    media = sum(dados) / len(dados)

    dados_ordenados = sorted(dados)
    n = len(dados)

    if n % 2 == 0:
        mediana = (dados_ordenados[n//2 - 1] + dados_ordenados[n//2]) / 2
    else:
        mediana = dados_ordenados[n//2]

    print("Média:", media)
    print("Mediana:", mediana)

dados = [10, 12, 15, 18, 20, 22, 25]
analisar_dados(dados)
