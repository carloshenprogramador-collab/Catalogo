/**
 * Catálogo Digital - Loja de Sofás
 * Script responsável por:
 *  - Pesquisa em tempo real pelo nome do produto
 *  - Efeito de fade-in escalonado nos cards ao carregar a página
 *  - Atualização automática do ano no rodapé
 */

document.addEventListener('DOMContentLoaded', () => {
    const campoPesquisa = document.getElementById('pesquisa');
    const grid = document.getElementById('grid-produtos');
    const cards = Array.from(document.querySelectorAll('.card'));
    const mensagemSemResultado = document.getElementById('sem-resultado');
    const anoSpan = document.getElementById('ano');

    // ---------- Ano automático no rodapé ----------
    if (anoSpan) {
        anoSpan.textContent = new Date().getFullYear();
    }

    // ---------- Fade-in escalonado dos cards ----------
    cards.forEach((card, indice) => {
        card.style.animationDelay = `${indice * 0.08}s`;
    });

    // ---------- Pesquisa em tempo real ----------
    if (campoPesquisa) {
        campoPesquisa.addEventListener('input', () => {
            const termo = campoPesquisa.value.trim().toLowerCase();
            let algumVisivel = false;

            cards.forEach((card) => {
                const nomeProduto = card.dataset.nome || '';
                const combina = nomeProduto.includes(termo);

                card.style.display = combina ? '' : 'none';
                if (combina) {
                    algumVisivel = true;
                }
            });

            if (mensagemSemResultado) {
                mensagemSemResultado.hidden = algumVisivel || termo === '';
            }
        });
    }
});
