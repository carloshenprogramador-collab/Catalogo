"""
Catálogo Digital de Sofás — Landing Page em Flask

Uso:
    pip install -r requirements.txt
    python app.py
    -> http://localhost:5000

Estrutura:
    app.py                  # servidor Flask
    produtos.json           # base de dados dos produtos (editável)
    templates/index.html    # template Jinja2
    static/css/styles.css   # estilos
    static/js/main.js       # busca em tempo real + fade-in
    static/img/             # fotos dos produtos e banner
    uploads/                # espaço reservado para futuro painel admin
"""

import json
from pathlib import Path

from flask import Flask, render_template

BASE_DIR = Path(__file__).resolve().parent
PRODUTOS_JSON = BASE_DIR / "produtos.json"

# Número de WhatsApp da loja (formato internacional, apenas dígitos).
# Ex.: 55 (Brasil) + DDD + número. Alterar aqui reflete em todos os botões.
WHATSAPP_NUMERO = "559991877773"

# Identidade da loja — usada no cabeçalho, navbar e rodapé do template.
# IMPORTANTE: "endereco" e "instagram" são usados em templates/index.html
# (rodapé e ícone da navbar) — se removidos daqui, o Jinja2 quebra a
# renderização com "'dict object' has no attribute ...".
LOJA = {
    "nome": "Casa & Conforto",
    "slogan": "Sofás artesanais feitos para durar uma vida inteira.",
    "banner": "banner.png",
    "endereco": "Rua Manoel Saraiva, 885 - Jardim São Luis",
    "instagram": "https://instagram.com/lucianosilva0731",
}

app = Flask(__name__)


def carregar_produtos():
    """Lê produtos.json a cada requisição — permite editar sem reiniciar o servidor."""
    try:
        with PRODUTOS_JSON.open(encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        app.logger.error("Não foi possível ler produtos.json: %s", exc)
        return []


@app.route("/")
def index():
    produtos = carregar_produtos()
    return render_template(
        "index.html",
        produtos=produtos,
        loja=LOJA,
        whatsapp_numero=WHATSAPP_NUMERO,
    )


if __name__ == "__main__":
    # debug=True recarrega automaticamente ao salvar arquivos.
    app.run(host="0.0.0.0", port=5000, debug=True)