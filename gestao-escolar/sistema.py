import sqlite3
from usuario import Usuario


class Sistema:
    def __init__(self):
        self.conn = sqlite3.connect("usuarios.db")
        self.cursor = self.conn.cursor()

        self.criar_tabela_usuarios()
        self.criar_tabela_login()
        self.verificar_e_adicionar_coluna()
        self.criar_admin_padrao()
        

    # TABELAS 
    def criar_tabela_usuarios(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                is_ativo BOOLEAN NOT NULL DEFAULT TRUE
                
            )
        """)
        self.conn.commit()

    def verificar_e_adicionar_coluna(self):
        # Verifica se a coluna is_ativo existe
        self.cursor.execute("PRAGMA table_info(usuarios)")
        colunas = [info[1] for info in self.cursor.fetchall()]
        
        if 'is_ativo' not in colunas:
            print(">>> Coluna 'is_ativo' não encontrada. Adicionando...")
            try:
                # O SQLite usa INTEGER para representar BOOLEAN, 1 (True) e 0 (False)
                self.cursor.execute("ALTER TABLE usuarios ADD COLUMN is_ativo INTEGER DEFAULT 1")
                self.conn.commit()
                print(">>> Coluna 'is_ativo' adicionada com sucesso!")
            except sqlite3.OperationalError as e:
                # Captura erro caso a coluna já tenha sido adicionada em outro processo, mas a verificação falhou
                print(f"Erro ao adicionar coluna, pode ser ignorado se a coluna existir: {e}")

    def criar_tabela_login(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios_login (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL
            )
        """)
        self.conn.commit()

    #  ADMIN PADRÃO
    def criar_admin_padrao(self):
        self.cursor.execute("SELECT * FROM usuarios_login")
        if not self.cursor.fetchone():
            # cria: usuário = admin | senha = 1234
            self.cursor.execute(
                "INSERT INTO usuarios_login (usuario, senha) VALUES (?, ?)",
                ("admin", "1234")
            )
            self.conn.commit()

    # LOGIN 
    def login(self, usuario, senha):
        self.cursor.execute(
            "SELECT * FROM usuarios_login WHERE usuario = ? AND senha = ?",
            (usuario, senha)
        )
        return self.cursor.fetchone() is not None

    #  CRUD Usuários 
    def cadastrar(self, nome, idade, email):
        try:
            self.cursor.execute(
                "INSERT INTO usuarios (nome, idade, email) VALUES (?, ?, ?)",
                (nome, idade, email)
            )
            self.conn.commit()
        except sqlite3.IntegrityError:
            raise ValueError("E-mail já cadastrado.")

    def listar(self):
        self.cursor.execute("SELECT nome, idade, email FROM usuarios WHERE is_ativo = 1")
        dados = self.cursor.fetchall()
        return [Usuario(nome, idade, email) for nome, idade, email in dados]

    def buscar(self, email):
        self.cursor.execute(
            "SELECT nome, idade, email FROM usuarios WHERE email = ?",
            (email,)
        )
        resultado = self.cursor.fetchone()

        if resultado:
            nome, idade, email = resultado
            return Usuario(nome, idade, email)
        return None
    
    def editar(self, email, novo_nome, nova_idade, novo_email):
        self.cursor.execute(
            "UPDATE usuarios SET nome = ?, idade = ?, email = ? WHERE email = ?",
            (novo_nome, nova_idade, novo_email, email)
        )
        self.conn.commit()
    
    def excluir(self, email):
        sql_update="UPDATE usuarios SET is_ativo = 0 WHERE email = ?"
        self.cursor.execute(sql_update,(email,))
        self.conn.commit()

    # Finalização
    def __del__(self):
        self.conn.close()
