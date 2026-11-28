# Conexão e criação da tabela no banco de dados
def criar_tabela():
    conexao = sqlite3.connect(db_file)
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS MATERIAL (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            cidade TEXT NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()