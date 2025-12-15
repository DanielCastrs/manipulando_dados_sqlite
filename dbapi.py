
# importando a biblioteca sqlite3
import sqlite3
# importando a biblioteca pathlib para manipular caminhos de arquivos
from pathlib import Path

ROOT_PATH = Path(__file__).parent

# criando conexão com o banco de dados
conexao =sqlite3.connect(ROOT_PATH / 'clientes.sqlite')
# criando um cursor para executar comandos SQL
cursor = conexao.cursor()

# configurando o cursor para retornar resultados como dicionários
cursor.row_factory = sqlite3.Row

def criar_tabela(conexao, cursor):
    cursor.execute("CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, nome VARCHAR(100), email VARCHAR(150))") 
    conexao.commit()
    
# criando a tabela clientes se ela não existir
# cursor.execute("CREATE TABLE clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, nome VARCHAR(100), email VARCHAR(150))")

def inserir_registro(conexao, cursor, nome, email):
    data =(nome, email)
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", data)
    conexao.commit()
    

def atualizar_registro(conexao, cursor, nome, email, id):
    data =(nome, email, id)
    cursor.execute("UPDATE clientes SET nome = ?, email = ? WHERE id = ?", data)
    conexao.commit()

def excluir_registro(conexao, cursor, id):
    data =(id,)
    cursor.execute("DELETE FROM clientes WHERE id = ?", data)
    conexao.commit()

def inserir_muitos(conexao, cursor, dados):
    # é usado para executar a mesma operação SQL várias vezes com diferentes conjuntos de parâmetros
    try:
        cursor.executemany("INSERT INTO clientes (nome, email) VALUES (?, ?)", dados)
        conexao.commit()
    except Exception as exc:
        print(f"Erro ao inserir dados: {exc}")
        conexao.rollback()
    
    
    
dados =[("maria", "maria@gmail.com"),
        ("luiza", "luiza@gmail.com"),
        ("ana", "ana@gmail.com"),
        ("paula", "paula@gmail.com"),]

def recuperar_cliente(cursor, id):
    cursor.execute("SELECT * FROM clientes WHERE id = ?", (id,))
    return cursor.fetchone()

def listar_clientes(cursor):
    cursor.execute("SELECT * FROM clientes")
    return cursor.fetchall()

cliente = listar_clientes(cursor)
for cliente in cliente:
    print(dict(cliente))

cliente = recuperar_cliente(cursor, 2)
print(dict(cliente))

print(f'Seja bem-vindo, {cliente["nome"]}!')


# cliente = recuperar_cliente(cursor, 2)
# print(cliente)
# inserir_muitos(conexao, cursor, dados)
# atualizar_registro(conexao, cursor, "Guilherme", "gui@gmail.com", 1)
# excluir_registro(conexao, cursor, 1)
# inserindo dados na tabela clientes
# data =("Daniel", "daniel@gmail.com")
# data =("joao", "joao@gmail.com")
# inserindo dados com o inser e execute
# cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", data)
# salvando as alterações no banco de dados com commit()'
# conexao.commit()