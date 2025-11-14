# Menu de bebidas e preços
cafe = 5
cappuccino = 7
chocolate = 6
cha = 4

print("Bem-vindo ao meu café! ")
print("Menu disponível:")
print("Café: €", cafe)
print("Cappuccino: €", cappuccino)
print("Chocolate: €", chocolate)
print("Chá: €", cha)

total_geral = 0

# Pedido 1
bebida1 = input("\nBebida #1 (ou escreva 'nenhuma'): ").lower()
if bebida1 != "nenhuma":
    match bebida1:
        case "café":
            preco1 = cafe
        case "cappuccino":
            preco1 = cappuccino
        case "chocolate":
            preco1 = chocolate
        case "chá":
            preco1 = cha
        case _:
            preco1 = 0
            print("Desculpe, não temos {} no menu.".format(bebida1))
    if preco1 > 0:
        quantidade1 = int(input("Quantas chávenas de {} quer? ".format(bebida1)))
        total1 = preco1 * quantidade1
        total_geral += total1
        print("Pediste {} x {}. Subtotal: € {}".format(quantidade1, bebida1, total1))
else:
    preco1 = 0
    total1 = 0

# Pedido 2
bebida2 = input("\nBebida #2 (ou escreva 'nenhuma'): ").lower()
if bebida2 != "nenhuma":
    match bebida2:
        case "café":
            preco2 = cafe
        case "cappuccino":
            preco2 = cappuccino
        case "chocolate":
            preco2 = chocolate
        case "chá":
            preco2 = cha
        case _:
            preco2 = 0
            print("Desculpe, não temos {} no menu.".format(bebida2))
    if preco2 > 0:
        quantidade2 = int(input("Quantas chávenas de {} quer? ".format(bebida2)))
        total2 = preco2 * quantidade2
        total_geral += total2
        print("Pediste {} x {}. Subtotal: € {}".format(quantidade2, bebida2, total2))
else:
    preco2 = 0
    total2 = 0

# Total final
print("\nTotal a pagar: € {}. Obrigado pelo pedido! ".format(total_geral))
