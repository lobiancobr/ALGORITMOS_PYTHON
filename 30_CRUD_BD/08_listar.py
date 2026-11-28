def listar():
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()

    cursor.execute('SELECT * FROM MATERIAL')
    registros = cursor.fetchall()

    for registro in registros:
        print(f"ID: {registro[0]}, Nome: {registro[1]}, Idade: {registro[2]}, Cidade: {registro[3]}")

    conexao.close()