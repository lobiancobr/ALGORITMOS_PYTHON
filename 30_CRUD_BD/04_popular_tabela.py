# Função para popular a tabela MATERIAL com 50 registros aleatórios
def popular_tabela():
    nomes = [
        "Alice", "Bruno", "Carla", "Daniel", "Elisa", "Fernando", "Gabriela",
        "Henrique", "Isabela", "João", "Karen", "Leonardo", "Marina", "Nicolas",
        "Olivia", "Pedro", "Quintino", "Renata", "Samuel", "Tatiana", "Ulisses",
        "Vera", "Wesley", "Xavier", "Yara", "Zeca"
    ]
    sobre_nomes = [
        "Barboza", "Almeida", "Cardozo", "Duarte", "Silva", "Moura", "Gomes",
        "Alves", "Andrade", "Barros", "Batista", "Borges", "Campos", "Carvalho",
        "Castro", "Costa", "Dias", "Freitas", "Fernandes", "Gonçalves", "Lima",
        "Lopes", "Machado", "Marques", "Medeiros", "Mendes"
    ]
    cidades = [
        "São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Porto Alegre",
        "Salvador", "Fortaleza", "Brasília", "Manaus", "Recife"
    ]
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()

    for _ in range(50):
        nome_completo = f"{random.choice(nomes)} {random.choice(sobre_nomes)}"
        idade = random.randint(18, 80)  # Idade entre 18 e 80
        cidade = random.choice(cidades)

        cursor.execute('''
            INSERT INTO MATERIAL (nome, idade, cidade) VALUES (?, ?, ?)
        ''', (nome_completo, idade, cidade))

    conexao.commit()
    conexao.close()

    # Mensagem de sucesso no console
    print("50 registros aleatórios adicionados com sucesso!")