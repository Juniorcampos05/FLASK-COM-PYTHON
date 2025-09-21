# Importamos o Flask e a função jsonify (para JSON) e render_template (para HTML)
from flask import Flask, jsonify, render_template

# Criamos a instância do Flask (nome da aplicação)
app = Flask(__name__)

# Dicionário com dados que serão retornados pela API
data = {
"nome": "Adalberto Júnior",
        "idade": 30,
        "email": "adalberto@email.com",
        "telefone": "(64) 99999-9999",
        "formacao": [
            {"curso": "Engenharia de Software", "instituicao": "Universidade unopar", "ano": 2025},
            {"curso": "HTML, CSS e JavaScript", "instituicao": "Curso Online Y", "ano": 2024}
        ],
        "experiencia": [
            {"cargo": "Desenvolvedor Frontend", "empresa": "Empresa A", "periodo": "2023 - 2024"},
            {"cargo": "Estágio em TI", "empresa": "Empresa B", "periodo": "2022 - 2023"}
        ],
        "skills": ["Python", "JavaScript", "Html","Css", "Flask", "APIs"]
    }

# -------------------------------
# ROTA 1 -> Página inicial (HTML)
# -------------------------------
@app.route("/")  # Quando acessarmos http://127.0.0.1:5000/
def index():
    # Renderiza o arquivo index.html que está dentro da pasta "templates"
    return render_template("index.html")

@app.route("/home.html")
def home():
    return render_template("home.html")
# -------------------------------
# ROTA 2 -> Retornar API em JSON
# -------------------------------
@app.route("/api", methods=["GET"])  # Quando acessarmos http://127.0.0.1:5000/api
def get_data():
    # Retorna o dicionário como JSON (automático no Flask)
    return jsonify(data)

# -------------------------------
# Executar o servidor Flask
# -------------------------------
if __name__ == "__main__":
    # debug=True -> reinicia sozinho ao salvar alterações
    app.run(debug=True)
