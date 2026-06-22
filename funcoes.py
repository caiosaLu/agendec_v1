import sqlite3

#Contato selecionado 
contato_selecionado = None


def validar_login(usuario, senha):
    conexao = sqlite3.connect('banco_agenda.db')
    cursor = conexao.cursor()

    cursor.execute('''
SELECT * FROM usuarios WHERE usuario = ? AND senha = ?''', (usuario, senha))
    
    resultado = cursor.fetchone()

    conexao.close()

    return resultado is not None


def buscar():
    conexao = sqlite3.connect('banco_agenda.db')
    cursor = conexao.cursor()

    cursor.execute('SELECT * FROM contatos')
    dados = cursor.fetchall()

    conexao.close()

    contatos =[]

    for contato in dados:
        contatos.append({
            'id': contato[0],
            'nome': contato[1],
            'telefone': contato[2],
            'email': contato[3]
        })

    return contatos

    
def selecionar(contato):
    global contato_selecionado
    contato_selecionado = contato['id']


def limpar():
    global contato_selecionado
    contato_selecionado = None


def salvar(nome, telefone, email):

    if nome == '':
        return False, 'Informe o nome', 'red'

    conexao = sqlite3.connect('banco_agenda.db')
    cursor = conexao.cursor()

    try:
        cursor.execute('''
INSERT INTO contatos (nome, telefone, email)
                       VALUES (?, ?, ?)''', (nome, telefone, email))

        conexao.commit()

        return True, 'Contato salvo!', 'green'

    except sqlite3.IntegrityError:
        return False, 'Email já cadastrado!', 'red'

    finally:
        conexao.close()


def excluir():
    global contato_selecionado

    if contato_selecionado is None:
        return False, 'Selecione um contato', 'red'

    conexao = sqlite3.connect('banco_agenda.db')
    cursor = conexao.cursor()

    cursor.execute('''
                DELETE FROM contatos
                WHERE id = ?''', (contato_selecionado,))

    conexao.commit()
    conexao.close() 
    contato_selecionado = None
    return True, 'Contato excluído!', 'green'          

#login
def cadastrar_usuario(usuario, senha):
    conexao = sqlite3.connect('banco_agenda.db')
    cursor = conexao.cursor()

    try:
        cursor.execute("""
INSERT INTO usuarios (usuario, senha) VALUES (?, ?)""", (usuario, senha))
        
        conexao.commit()
        return True, "Usuário cadastrado"
    
    except sqlite3.IntegrityError:
        return False, "Usuário já existe!"
    
    finally:
        conexao.close()

def recuperar_senha(usuario):
    conexao = sqlite3.connect('banco_agenda.db')
    cursor = conexao.cursor()

    cursor.execute(
        'SELECT senha FROM usuarios WHERE usuario = ?',
        (usuario,)
    )

    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return resultado[0]

    return None