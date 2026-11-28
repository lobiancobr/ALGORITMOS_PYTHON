def excluir(id_registro):
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()

    cursor.execute('DELETE FROM MATERIAL WHERE id = ?', (id_registro,))
    conexao.commit()

    if cursor.rowcount > 0:
        print(f"Registro com ID {id_registro} excluído com sucesso.")
    else:
        print(f"Nenhum registro encontrado com ID {id_registro}.")

    conexao.close()