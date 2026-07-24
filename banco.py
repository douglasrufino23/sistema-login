from flask import Flask, request, jsonify, render_template
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

NOME_DB = 'users'

def init_db():
    banco = sqlite3.connect(NOME_DB)
    cursor = banco.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cadastros (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT NOT NULL,
                   usuario TEXT NOT NULL UNIQUE,
                   senha TEXT NOT NULL)
                   ''');

    banco.commit()
    banco.close()



@app.route('/login', methods = ['POST'])
def login():
    dados = request.json
    user = dados.get('usuario')
    senha = dados.get('senha')

    try:
        banco = sqlite3.connect(NOME_DB)
        cursor = banco.cursor()

        cursor.execute("SELECT senha FROM cadastros WHERE usuario = ?", (user,))
        senha_db = cursor.fetchone()
        banco.commit()
        banco.close()

        if senha_db[0] == 'none':
            return jsonify({'sucesso': 'Usuario nao existe'})

        elif check_password_hash(senha_db[0], senha):
            return jsonify({'sucesso': 'Login efetuado!'}), 200


        else:
            return jsonify({'sucesso': 'Senha inválida.'}), 400
        
        
    except sqlite3.IntegrityError as a:
        erro = str(a)
        return jsonify({'erro': 'Erro ao fazer login.'}), 500
    

@app.route('/cadastrar', methods = ['POST'])
def cadastro():
    dados = request.json
    nome = dados.get('nome')
    usuario = dados.get('usuario')
    senha_bruta = dados.get('senha')
    senha = generate_password_hash(senha_bruta)
    
    try:
        with sqlite3.connect(NOME_DB) as banco:
            cursor = banco.cursor()
            cursor.execute("INSERT INTO cadastros (nome, usuario, senha) VALUES ( ?, ?, ?)", (nome, usuario, senha))
            banco.commit()
            return jsonify({'sucesso': 'Cadastrado com sucesso!'}), 200
    
    except sqlite3.IntegrityError as a:
        erro = str(a)

        if 'UNIQUE' in erro:
            return jsonify({'erro': 'Usuário já cadastrado!'}), 400
            
        
        else:
            return jsonify({'erro': 'Erro ao cadastrar.'}), 500
    
        
        


            


if __name__ == '__main__':
    app.run(debug=True)
