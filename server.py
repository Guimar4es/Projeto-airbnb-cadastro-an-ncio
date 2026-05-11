from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def conectar():
    return sqlite3.connect("database.db")

@app.route("/cadastro", methods=["POST"])
def cadastro():

    dados = request.json

    nome = dados["nome"]
    email = dados["email"]
    senha = dados["senha"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
    "INSERT INTO usuarios (nome,email,senha) VALUES (?,?,?)",
    (nome,email,senha)
    )

    conn.commit()
    conn.close()

    return jsonify({"mensagem":"Usuário cadastrado"})


@app.route("/login", methods=["POST"])
def login():

    dados = request.json

    email = dados["email"]
    senha = dados["senha"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
    "SELECT * FROM usuarios WHERE email=? AND senha=?",
    (email,senha)
    )

    usuario = cursor.fetchone()

    conn.close()

    if usuario:
        return jsonify({"mensagem":"Login OK"})
    else:
        return jsonify({"mensagem":"Usuário inválido"}),401

@app.route("/anuncios", methods=["POST"])
def criar_anuncio():

    dados = request.json

    titulo = dados["titulo"]
    descricao = dados["descricao"]
    preco = dados["preco"]
    cidade = dados["cidade"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO anuncios (titulo, descricao, preco, cidade) VALUES (?,?,?,?)",
        (titulo, descricao, preco, cidade)
    )

    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Anúncio criado"})

@app.route("/anuncios", methods=["GET"])
def listar_anuncios():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM anuncios")
    dados = cursor.fetchall()

    conn.close()

    anuncios = []

    for a in dados:
        anuncios.append({
            "id": a[0],
            "titulo": a[1],
            "descricao": a[2],
            "preco": a[3],
            "cidade": a[4]
        })

    return jsonify(anuncios)

app.run(debug=True)