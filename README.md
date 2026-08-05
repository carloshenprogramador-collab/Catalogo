# Catálogo Digital de Sofás

Landing page premium em **Flask + Jinja2**, pensada para o link da bio do Instagram.

## Como rodar

```bash
cd CatalogoInstagram
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Abra <http://localhost:5000>.

## Estrutura

```
CatalogoInstagram/
├── app.py                 # servidor Flask
├── produtos.json          # base de dados (edite à vontade)
├── requirements.txt
├── static/
│   ├── css/styles.css
│   ├── js/main.js
│   └── img/               # banner.jpg + fotos dos produtos
├── templates/
│   └── index.html
└── uploads/                # reservado para futuro painel admin
```

## Editar produtos

Basta abrir `produtos.json` e alterar/adicionar itens. Cada item:

```json
{
  "id": 1,
  "nome": "Sofá Lateral",
  "preco": "R$ 450,00",
  "descricao": "Sofá grande de ótima qualidade, feito à mão.",
  "imagem": "sofa.jpg"
}
```

Coloque a foto correspondente em `static/img/`. A página recarrega o JSON
a cada requisição — não precisa reiniciar o servidor.

## Alterar o WhatsApp

Em `app.py`, edite a constante `WHATSAPP_NUMERO` (formato internacional, só
dígitos — ex.: `5599918777773`).

## Recursos

- Design premium inspirado em Apple / IKEA / Tok&Stok
- Totalmente responsivo (mobile-first)
- Busca em tempo real por nome
- Fade-in dos cards ao rolar
- Botão flutuante do WhatsApp com animação
- Lazy loading nas imagens
- Código separado (HTML / CSS / JS) e comentado
- Preparado para um futuro painel administrativo (pasta `uploads/`)