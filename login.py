import customtkinter as ctk
import sqlite3
import funcoes

#Config aparência
ctk.set_appearance_mode('dark')

#Criação das funções de funcionalidades
def cadastrar():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    ok, msg = funcoes.cadastrar_usuario(usuario, senha)

    resultado_login.configure(text=msg)
    
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if funcoes.validar_login(usuario, senha):
        resultado_login.configure(text='Login realizado!')

        app.destroy()

        import agenda

    else:
        resultado_login.configure(text='Usuário ou senha inválida!')

    print('login')

def recuperar():
    usuario = campo_usuario.get()

    senha = funcoes.recuperar_senha(usuario)

    if senha:
        resultado_login.configure(
            text=f'Senha: {senha}'
        )
    else:
        resultado_login.configure(
            text='Usuário não encontrado'
        )


#Criação da janela principal
app = ctk.CTk()
app.title('Sistema de login')
app.geometry('500x500')
titulo = ctk.CTkLabel(app, text='Bem-Vindo a Agendec', font=('Roboto', 24, 'bold'))
titulo.pack(pady=10)

#Criação dos campos
#Label
label_usuario = ctk.CTkLabel(app,text='Usuário:')
label_usuario.pack(pady=10)
#Entry
campo_usuario = ctk.CTkEntry(app,placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)
#Label
label_senha = ctk.CTkLabel(app,text='Senha:')
label_senha.pack(pady=10)
#Entry
campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua Senha', show = '*')
campo_senha.pack(pady=10)
#Button
botao_login = ctk.CTkButton(app,text='Login', command=validar_login)
botao_login.pack(pady=10)

#Campo feedback de login
resultado_login = ctk.CTkLabel(app,text='')
resultado_login.pack(pady=10)

#Cadastrar
botao_cadastrar = ctk.CTkButton(
    app,
    text="Cadastrar Usuário",
    command=cadastrar
)
botao_cadastrar.pack(pady=5)

#Recuperar senha
botao_recuperar = ctk.CTkButton(
    app,
    text='Recuperar Senha',
    command=recuperar
)
botao_recuperar.pack(pady=5)


#Inicar app
app.mainloop()