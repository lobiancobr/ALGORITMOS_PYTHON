def deletar_csv():
    linhas = []
    with open("dados.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            if linha[0] != "3":  # Mantém apenas registros diferentes do ID 3
                linhas.append(linha)

    with open("dados.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(linhas)
    print("Registro deletado com sucesso!")

deletar_csv()
ler_csv()