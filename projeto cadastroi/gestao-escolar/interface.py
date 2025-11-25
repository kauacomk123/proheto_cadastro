# interface.py

import tkinter as tk
from tkinter import messagebox, simpledialog
from sistema import Sistema


class AppTk:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Cadastro")
        self.root.geometry("300x260")

        self.sistema = Sistema()

        titulo = tk.Label(root, text="Sistema de Cadastro", font=("Arial", 16))
        titulo.pack(pady=10)

        tk.Button(root, text="Cadastrar Usuário", width=25, command=self.janela_cadastrar).pack(pady=5)
        tk.Button(root, text="Listar Usuários", width=25, command=self.janela_listar).pack(pady=5)
        tk.Button(root, text="Buscar Usuário", width=25, command=self.janela_buscar).pack(pady=5)
        tk.Button(root, text="Editar Usuário", width=25, command=self.janela_editar).pack(pady=5)
        tk.Button(root, text="Excluir Usuário", width=25, command=self.janela_excluir).pack(pady=5)
        tk.Button(root, text="Sair", width=25, command=root.quit).pack(pady=5)


    # ----------------------------- CADASTRO -----------------------------
    def janela_cadastrar(self):
        win = tk.Toplevel()
        win.title("Cadastrar Usuário")
        win.geometry("300x230")

        tk.Label(win, text="Nome:").pack()
        entry_nome = tk.Entry(win)
        entry_nome.pack()

        tk.Label(win, text="Idade:").pack()
        entry_idade = tk.Entry(win)
        entry_idade.pack()

        tk.Label(win, text="E-mail:").pack()
        entry_email = tk.Entry(win)
        entry_email.pack()

        def salvar():
            nome = entry_nome.get()
            idade = entry_idade.get()
            email = entry_email.get()

            if not nome or not idade or not email:
                messagebox.showerror("Erro", "Todos os campos são obrigatórios!")
                return

            self.sistema.cadastrar(nome, idade, email)
            messagebox.showinfo("Sucesso", "Usuário cadastrado!")
            win.destroy()

        tk.Button(win, text="Salvar", command=salvar).pack(pady=10)


    # ----------------------------- LISTAR -----------------------------
    def janela_listar(self):
        win = tk.Toplevel()
        win.title("Lista de Usuários")
        win.geometry("350x300")

        usuarios = self.sistema.listar()

        if not usuarios:
            tk.Label(win, text="Nenhum usuário cadastrado.").pack(pady=20)
            return

        text_area = tk.Text(win, width=40, height=15)
        text_area.pack(pady=10)

        for u in usuarios:
            text_area.insert(tk.END, f"Nome: {u.nome}\nIdade: {u.idade}\nEmail: {u.email}\n----------------------\n")


    # ----------------------------- BUSCAR -----------------------------
    def janela_buscar(self):
        email = simpledialog.askstring("Buscar Usuário", "Digite o e-mail:")

        if not email:
            return

        usuario = self.sistema.buscar(email)

        if usuario:
            messagebox.showinfo(
                "Usuário Encontrado",
                f"Nome: {usuario.nome}\nIdade: {usuario.idade}\nEmail: {usuario.email}"
            )
        else:
            messagebox.showwarning("Não encontrado", "Nenhum usuário com esse e-mail.")

    # Editar
    def janela_editar(self):
        email = simpledialog.askstring("Editar Usuário", "Digite o e-mail do usuário a ser editado:")

        if not email:
            return

        usuario = self.sistema.buscar(email)

        if not usuario:
            messagebox.showwarning("Não encontrado", "Nenhum usuário com esse e-mail.")
            return

        win = tk.Toplevel()
        win.title("Editar Usuário")
        win.geometry("300x230")

        tk.Label(win, text="Nome:").pack()
        entry_nome = tk.Entry(win)
        entry_nome.insert(0, usuario.nome)
        entry_nome.pack()

        tk.Label(win, text="idade:").pack()
        entry_idade = tk.Entry(win)
        entry_idade.insert(0, usuario.idade)
        entry_idade.pack()

        tk.Label(win, text="email:").pack()
        entry_email = tk.Entry(win)
        entry_email.insert(0, usuario.email)
        entry_email.pack()

        def salvar_edicao():
            novo_nome = entry_nome.get().strip()
            nova_idade = entry_idade.get().strip()
            novo_email = entry_email.get().strip()

            if not novo_nome or not nova_idade or not novo_email:
                messagebox.showerror("Erro", "Todos os campos são obrigatórios!")
                return
            try:
                self.sistema.editar(email, novo_nome, nova_idade, novo_email)
            except TypeError:
                self.sistema.editar(email, novo_nome, nova_idade, novo_email)


            messagebox.showinfo("Sucesso", "Usuário editado!")
            win.destroy()

        tk.Button(win, text="Salvar", command=salvar_edicao).pack(pady=10)

#excluir
    def janela_excluir(self):
        email = simpledialog.askstring("inativar Usuario", "digite o email do usuario a ser excluido")
        if not email:
            return
        
        usuario =self.sistema.buscar(email)

      #  if not usuario:
       #     messagebox.showwarning("Não encotrado", "Nenhum usuario ativo com esse email")
        #    return
        confirma = messagebox.askyesno("comfirmaçao", f"Tem certeza que deseja excluir o usuario: {usuario.nome}?")
        if confirma:
            self.sistema.excluir(email)
            messagebox.showinfo("sucesso", f"Usuario {usuario.nome} foi excluido")
        else:
            messagebox.showinfo("Cancelado", "Operaçao cancelada")



            

    


   