def alterar(id_registro, novo_nome, nova_idade, nova_cidade):
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()

    cursor.execute('''
        UPDATE MATERIAL SET nome = ?, idade = ?, cidade = ? WHERE id = ?
    ''', (novo_nome, nova_idade, nova_cidade, id_registro))
    conexao.commit()

    if cursor.rowcount > 0:
        print(f"Registro com ID {id_registro} alterado com sucesso.")
    else:
        print(f"Nenhum registro encontrado com ID {id_registro}.")

    conexao.close()