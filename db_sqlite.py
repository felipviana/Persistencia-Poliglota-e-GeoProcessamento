import sqlite3

def criar_tabelas():
    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS municipios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        estado TEXT NOT NULL,
        pais TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

def inserir_municipio(nome, estado, pais):
    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO municipios (nome, estado, pais) VALUES (?, ?, ?)", (nome, estado, pais))
    conn.commit()
    conn.close()

def listar_municipios():
    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM municipio")
    rows = cursor.fetchall()
    conn.close()
    return rows
