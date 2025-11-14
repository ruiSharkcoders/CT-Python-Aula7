dia = "Quarta-feira"

match dia:
    case "Segunda-feira":
        atividade = "Começa a semana com exercício físico."
    case "Terça-feira":
        atividade = "Participa em reuniões de equipa."
    case "Quarta-feira":
        atividade = "Trabalha nas tarefas do projeto."
    case "Quinta-feira":
        atividade = "Planeia a semana seguinte."
    case "Sexta-feira":
        atividade = "Conclui o trabalho e relaxa."
    case "Sábado":
        atividade = "Desfruta de atividades de lazer."
    case "Domingo":
        atividade = "Descansa e recarrega energias para a próxima semana."
    case _:
        atividade = "Dia inválido."

print(atividade) 