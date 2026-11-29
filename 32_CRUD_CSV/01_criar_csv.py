import csv

def criar_csv():
    with open("dados.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["ID", "Nome", "Idade", "Profissão"])  # Cabeçalho
        escritor.writerow([1, "Ana", 25, "Engenheira"])
        escritor.writerow([2, "Bruno", 30, "Professor"])
        escritor.writerow([3, "Clara", 28, "Designer"])
    print("Arquivo CSV criado com sucesso!")

criar_csv()