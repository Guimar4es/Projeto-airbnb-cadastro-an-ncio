import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE usuarios(

id INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT,
email TEXT,
senha TEXT

)

""")

cursor.execute("""
CREATE TABLE anuncios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
titulo TEXT,
descricao TEXT,
preco REAL,
cidade TEXT
)
""")


conn.commit()
conn.close()

print("Banco criado")