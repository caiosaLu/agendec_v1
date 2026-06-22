import customtkinter as ctk
import funcoes

ctk.set_appearance_mode('dark')

ctt = ctk.CTk()
ctt.title('Agendec - Contatos')
ctt.geometry('800x800')


#Título
contato = ctk.CTkLabel(ctt, text='Contatos', font=('Roboto', 24, 'bold'))
contato.pack(pady=10)

#Filtro
campo_busca = ctk.CTkEntry(ctt, placeholder_text='Pesquisar contato')
campo_busca.pack(padx=20, pady=5, fill='x')

#Lista
lista = ctk.CTkScrollableFrame(ctt, height=150)
lista.pack(padx=20, pady=5, fill='x')

#Formulário
campo_nome = ctk.CTkEntry(ctt, placeholder_text='Nome')
campo_nome.pack(padx=20, pady= 5, fill='x')

campo_telefone = ctk.CTkEntry(ctt, placeholder_text='Telefone')
campo_telefone.pack(padx=20, pady=5, fill='x')

campo_email = ctk.CTkEntry(ctt, placeholder_text='Email')
campo_email.pack(padx=20, pady=5, fill='x')

label_status = ctk.CTkLabel(ctt, text='')
label_status.pack(pady=5)

def atualizar_lista(filtro=''):
    for w in lista.winfo_children():
        w.destroy()

    for c in funcoes.buscar():

        if filtro:
            if filtro.lower() not in c['nome'].lower():
                continue

        ctk.CTkButton(
            lista,
            text=f"{c['nome']} | {c['telefone']}",
            anchor='w',
            fg_color='transparent',
            hover_color='#2a2a2a',
            command=lambda x=c: selecionar(x)
        ).pack(fill='x', pady=2)

def pesquisar(event=None):
    atualizar_lista(campo_busca.get())

#Conecta o campo à função de pesquisa
campo_busca.bind('<KeyRelease>', pesquisar)

def selecionar(c):
    funcoes.selecionar(c)
    campo_nome.delete(0, 'end'); campo_nome.insert(0, c['nome'])
    campo_telefone.delete(0, 'end'); campo_telefone.insert(0, c['telefone'])
    campo_email.delete(0, 'end'); campo_email.insert(0, c['email'])
    label_status.configure(text='Contato selecionado.', text_color='gray')

def limpar():
    funcoes.limpar()
    campo_nome.delete(0, 'end')
    campo_telefone.delete(0, 'end')
    campo_email.delete(0, 'end')
    label_status.configure(text='')

def salvar():
    ok, msg, cor = funcoes.salvar(
        campo_nome.get().strip(),
        campo_telefone.get().strip(),
        campo_email.get().strip()
    )
    label_status.configure(text=msg, text_color=cor)
    if ok:
        limpar()
        atualizar_lista()

def excluir():
    ok, msg, cor = funcoes.excluir()
    label_status.configure(text=msg, text_color=cor)
    if ok:
        limpar() 
        atualizar_lista()
    

frame_btn = ctk.CTkFrame(ctt, fg_color='transparent')
frame_btn.pack(pady=10)

ctk.CTkButton(frame_btn, text='Novo', width=100, fg_color='gray', command=limpar).pack(side='left', padx=5)
ctk.CTkButton(frame_btn, text='Salvar', width=100, command=salvar).pack(side='left', padx=5)
ctk.CTkButton(frame_btn, text='Excluir', width=100, fg_color='#c0392b', hover_color='#922b21', command=excluir).pack(side='left', padx=5)


atualizar_lista()

ctt.mainloop()