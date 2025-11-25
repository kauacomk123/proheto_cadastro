# login.py

import tkinter as tk
from tkinter import messagebox
from sistema import Sistema
from interface import AppTk


class TelaLogin:
    def __init__(self, root):
        self.root = root
        self.root.title("Login do Sistema")
        self.root.geometry("300x230")

        self.sistema = Sistema()

        tk.Label(root, text="Acesso ao Sistema", font=("Arial", 16)).pack(pady=10)

        tk.Label(root, text="Usuário:").pack()
        self.entry_user = tk.Entry(root)
        self.entry_user.pack()

        tk.Label(root, text="Senha:").pack()
        self.entry_senha = tk.Entry(root, show="*")
        self.entry_senha.pack()

        tk.Button(root, text="Entrar", width=20, command=self.fazer_login).pack(pady=10)

    def fazer_login(self):
        usuario = self.entry_user.get()
        senha = self.entry_senha.get()

        if self.sistema.login(usuario, senha):
            messagebox.showinfo("Sucesso", "Login realizado!")
            self.abrir_sistema()
        else:
            messagebox.showerror("Erro", "Usuário ou senha incorretos.")

    def abrir_sistema(self):
        # fecha janela de login
        self.root.destroy()

        # abre sistema principal
        nova_janela = tk.Tk()
        AppTk(nova_janela)
        nova_janela.mainloop()
