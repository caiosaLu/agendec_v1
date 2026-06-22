import sqlite3

# Conectando com o banco de dados
conexao = sqlite3.connect('banco_agenda.db')

# Criando um cursor
cursor = conexao.cursor()

# Escrevendo um comando SQL para criar uma tabela
# Tabela contatos
cursor.execute("""
CREATE TABLE IF NOT EXISTS contatos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                telefone TEXT,
                email TEXT UNIQUE NOT NULL
                )
""")

#Tabela Usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               usuario TEXT UNIQUE NOT NULL,
               senha TEXT NOT NULL
               )
""")


# Salvando alterações no banco de dados
conexao.commit()

# Fechando a conexão no banco de dados
conexao.close()

print('Banco de agenda criado com sucesso!')