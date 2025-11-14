nome = input("Qual é o teu nome? ")
nota = input("Quanto tiraste a portugues? (0-3): ")

match nota:
    case "1":
        print("Passate a portugues com 1")
    case "2":
        print("Passate a portugues com 2")
    case "3":
        print("Passate a portugues com 3")
    case _:
        print("Não passaste a portugues")

print(f"Sou o {nome} e tirei {nota} a portugues")