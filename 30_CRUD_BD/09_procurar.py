def procurar(nome):
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()

    cursor.execute('SELECT * FROM MATERIAL WHERE nome LIKE ?', (f'%{nome}%',))
    registros = cursor.fetchall()

    if registros:
        for registro in registros:
            print(f"ID: {registro[0]}, Nome: {registro[1]}, Idade: {registro[2]}, Cidade: {registro[3]}")
    else:
        print("Nenhum registro encontrado.")

    conexao.close()