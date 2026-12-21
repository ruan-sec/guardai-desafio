import sqlite3

# EXEMPLO VULNERAVEL (NUNCA USAR EM PRODUCAO)
def login_vulneravel(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone()

# EXEMPLO CORRIGIDO (CONSULTA PARAMETRIZADA)
def login_seguro(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
