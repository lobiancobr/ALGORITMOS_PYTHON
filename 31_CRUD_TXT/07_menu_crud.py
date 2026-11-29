import os

def criar_arquivo():
    with open("exemplo.txt", "w") as arquivo:
        texto = input("Digite o texto para salvar no arquivo: ")
        arquivo.write(texto + "\n")
    print("Arquivo criado!")

def ler_arquivo():
    try:
        with open("exemplo.txt", "r") as arquivo:
            print("\n--- Conteúdo do Arquivo ---")
            print(arquivo.read())
    except FileNotFoundError:
        print("Arquivo não encontrado.")

def listar_linhas():
    try:
        with open("exemplo.txt", "r") as arquivo:
            linhas = arquivo.readlines()
            print("\n--- Linhas do Arquivo ---")
            for i, linha in enumerate(linhas):
                print(f"{i + 1}: {linha.strip()}")
    except FileNotFoundError:
        print("Arquivo não encontrado.")

def adicionar_texto():
    with open("exemplo.txt", "a") as arquivo:
        texto = input("Digite o texto para adicionar: ")
        arquivo.write(texto + "\n")
    print("Texto adicionado!")

def alterar_linha():
    try:
        with open("exemplo.txt", "r") as arquivo:
            linhas = arquivo.readlines()

        listar_linhas()
        linha_num = int(input("Digite o número da linha para modificar: ")) - 1

        if 0 <= linha_num < len(linhas):
            novo_texto = input("Digite o novo texto: ")
            linhas[linha_num] = novo_texto + "\n"

            with open("exemplo.txt", "w") as arquivo:
                arquivo.writelines(linhas)
            print("Linha alterada com sucesso!")
        else:
            print("Número de linha inválido.")
    except FileNotFoundError:
        print("Arquivo não encontrado.")
    except ValueError:
        print("Entrada inválida.")

def excluir_arquivo():
    if os.path.exists("exemplo.txt"):
        os.remove("exemplo.txt")
        print("Arquivo deletado!")
    else:
        print("Arquivo não encontrado.")

while True:
    print("\n===== MENU =====")
    print("1. Criar Arquivo")
    print("2. Ler Arquivo")
    print("3. Listar Linhas")
    print("4. Adicionar Texto")
    print("5. Alterar Linha")
    print("6. Excluir Arquivo")
    print("7. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        criar_arquivo()
    elif opcao == "2":
        ler_arquivo()
    elif opcao == "3":
        listar_linhas()
    elif opcao == "4":
        adicionar_texto()
    elif opcao == "5":
        alterar_linha()
    elif opcao == "6":
        excluir_arquivo()
    elif opcao == "7":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")