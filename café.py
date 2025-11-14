# Pergunta ao utilizador qual bebida pretende
bebida = input("Qual bebida quer pedir? (café, cappuccino, chocolate, chá) ").lower()

# Usando match-case para determinar o preço da bebida
match bebida:
    case "café":
        preco = 5
    case "cappuccino":
        preco = 7
    case "chocolate":
        preco = 6
    case "chá":
        preco = 4
    case _:
        preco = 0

# Verificar se a bebida existe no menu
if preco > 0:
    # Perguntar a quantidade de chávenas
    quantidade = int(input("Quantas chávenas quer? "))

    # Calcular o total
    total = preco * quantidade

    # Mostrar mensagem divertida usando format
    print("Pediste {} chávenas de {}. O preço de cada uma é € {}.".format(quantidade, bebida, preco))
    print("O total a pagar é € {}. Bom apetite! ☕😄".format(total))
else:
    print("Desculpe, não temos {} no menu.".format(bebida))
