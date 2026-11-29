import csv
import os

def criar_csv():
    with open("dados.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["ID", "Nome", "Idade", "Profissão"])
    print("Arquivo CSV criado!")

def adicionar_registro():
    with open("dados.csv", "a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        id = input("ID: ")
        nome = input("Nome: ")
        idade = input("Idade: ")
        profissao = input("Profissão: ")
        escritor.writerow([id, nome, idade, profissao])
    print("Registro adicionado!")

def listar_registros():
    with open("dados.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            print(linha)

def atualizar_registro():
    id_alterar = input("Digite o ID do registro a alterar: ")
    linhas = []

    with open("dados.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            if linha[0] == id_alterar:
                linha[1] = input("Novo Nome: ")
                linha[2] = input("Nova Idade: ")
                linha[3] = input("Nova Profissão: ")
            linhas.append(linha)

    with open("dados.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(linhas)
    print("Registro atualizado!")

def deletar_registro():
    id_deletar = input("Digite o ID do registro a excluir: ")
    linhas = []

    with open("dados.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            if linha[0] != id_deletar:
                linhas.append(linha)

    with open("dados.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(linhas)
    print("Registro deletado!")

def excluir_arquivo():
    if os.path.exists("dados.csv"):
        os.remove("dados.csv")
        print("Arquivo CSV excluído!")
    else:
        print("Arquivo não encontrado.")

while True:
    print("\n===== MENU CSV =====")
    print("1. Criar Arquivo CSV")
    print("2. Adicionar Registro")
    print("3. Listar Registros")
    print("4. Atualizar Registro")
    print("5. Deletar Registro")
    print("6. Excluir Arquivo CSV")
    print("7. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        criar_csv()
    elif opcao == "2":
        adicionar_registro()
    elif opcao == "3":
        listar_registros()
    elif opcao == "4":
        atualizar_registro()
    elif opcao == "5":
        deletar_registro()
    elif opcao == "6":
        excluir_arquivo()
    elif opcao == "7":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")