def inserir(nome, idade, cidade):
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()

    cursor.execute('''
        INSERT INTO MATERIAL (nome, idade, cidade) VALUES (?, ?, ?)
    ''', (nome, idade, cidade))

    conexao.commit()
    conexao.close()
    print(f"Registro inserido: {nome}, {idade} anos, {cidade}")