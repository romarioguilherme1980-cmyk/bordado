import os

from flask import Flask, render_template_string


app = Flask(__name__)


def format_brl(value: float) -> str:
    """Formata valores no padrão brasileiro."""
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# Dados exibidos na vitrine e usados no calculo do pedido.
TOWELS = [
    {
        "name": "Toalha Pequena",
        "size": "144 x 144",
        "price": 40.0,
        "price_label": format_brl(40.0),
        "details": "Bordado incluso",
    },
    {
        "name": "Toalha de Rosto",
        "size": "200 x 200",
        "price": 60.0,
        "price_label": format_brl(60.0),
        "details": "Bordado incluso",
    },
    {
        "name": "Toalha de Banho",
        "size": "240 x 280",
        "price": 130.0,
        "price_label": format_brl(130.0),
        "details": "Bordado incluso",
    },
]

# Foi usado o destino do hyperlink informado pelo usuario.
WHATSAPP_URL = "https://wa.me/5599984178717"


# Template unico com todo o HTML, CSS e JavaScript embutidos.
TEMPLATE = """
<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Carla Bordados | Toalhas Bordadas</title>
    <meta
        name="description"
        content="Carla Bordados: toalhas bordadas com carinho, elegancia e perfeicao em cada detalhe."
    >
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link
        href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700;800&family=Poppins:wght@300;400;500;600;700&display=swap"
        rel="stylesheet"
    >
    <style>
        :root {
            --bg: #050505;
            --bg-soft: #0c0b09;
            --panel: rgba(255, 255, 255, 0.05);
            --panel-strong: rgba(255, 255, 255, 0.08);
            --gold: #d4af37;
            --gold-strong: #f3d77a;
            --gold-deep: #9f7b1a;
            --gold-glow: rgba(212, 175, 55, 0.18);
            --line: rgba(212, 175, 55, 0.28);
            --text: #f8f3ea;
            --muted: #cfc5b2;
            --shadow: 0 22px 50px rgba(0, 0, 0, 0.35);
            --radius-xl: 30px;
            --radius-lg: 24px;
            --radius-md: 18px;
        }

        * {
            box-sizing: border-box;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            margin: 0;
            min-height: 100vh;
            font-family: "Poppins", sans-serif;
            color: var(--text);
            background:
                radial-gradient(circle at top, rgba(212, 175, 55, 0.18), transparent 28%),
                radial-gradient(circle at 85% 18%, rgba(212, 175, 55, 0.1), transparent 18%),
                linear-gradient(180deg, #080808 0%, #040404 46%, #0a0804 100%);
            overflow-x: hidden;
        }

        body::before,
        body::after {
            content: "";
            position: fixed;
            inset: auto;
            border-radius: 999px;
            pointer-events: none;
            z-index: 0;
        }

        body::before {
            width: 230px;
            height: 230px;
            top: 10%;
            right: -90px;
            background: radial-gradient(circle, rgba(243, 215, 122, 0.18), transparent 70%);
            filter: blur(10px);
        }

        body::after {
            width: 280px;
            height: 280px;
            left: -120px;
            bottom: 10%;
            background: radial-gradient(circle, rgba(159, 123, 26, 0.16), transparent 72%);
            filter: blur(14px);
        }

        a {
            color: inherit;
            text-decoration: none;
        }

        .splash-screen {
            position: fixed;
            inset: 0;
            z-index: 30;
            display: grid;
            place-items: center;
            padding: 28px;
            background:
                linear-gradient(180deg, rgba(3, 3, 3, 0.98), rgba(8, 8, 8, 0.98)),
                radial-gradient(circle at center, rgba(212, 175, 55, 0.14), transparent 40%);
            transition: opacity 0.9s ease, visibility 0.9s ease;
        }

        .splash-screen::before {
            content: "";
            position: absolute;
            width: min(80vw, 360px);
            aspect-ratio: 1;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(243, 215, 122, 0.2), transparent 65%);
            filter: blur(15px);
        }

        .splash-inner {
            position: relative;
            z-index: 1;
            max-width: 540px;
            text-align: center;
            animation: fadeInScale 1.2s ease both;
        }

        .splash-label,
        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            padding: 8px 16px;
            border-radius: 999px;
            border: 1px solid rgba(212, 175, 55, 0.24);
            background: rgba(255, 255, 255, 0.04);
            color: var(--gold-strong);
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.18em;
            text-transform: uppercase;
        }

        .splash-title {
            margin: 22px 0 14px;
            color: var(--gold-strong);
            font-family: "Playfair Display", serif;
            font-size: clamp(3rem, 14vw, 5.4rem);
            line-height: 0.96;
            text-shadow: 0 8px 24px rgba(212, 175, 55, 0.18);
        }

        .splash-copy {
            margin: 0 auto;
            max-width: 460px;
            color: var(--muted);
            font-size: 1rem;
            line-height: 1.8;
        }

        body.ready .splash-screen {
            opacity: 0;
            visibility: hidden;
            pointer-events: none;
        }

        main {
            position: relative;
            z-index: 1;
            padding: 22px 18px calc(118px + env(safe-area-inset-bottom));
            opacity: 0;
            transform: translateY(18px);
            transition: opacity 0.9s ease, transform 0.9s ease;
        }

        body.ready main {
            opacity: 1;
            transform: translateY(0);
        }

        .hero {
            min-height: 100vh;
            display: flex;
            align-items: center;
        }

        .hero-card,
        .product-card,
        .order-panel {
            position: relative;
            overflow: hidden;
            border: 1px solid var(--line);
            box-shadow: var(--shadow);
            backdrop-filter: blur(20px);
        }

        .hero-card {
            width: min(100%, 620px);
            padding: 28px;
            border-radius: var(--radius-xl);
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0.03)),
                rgba(9, 9, 9, 0.8);
        }

        .hero-card::before,
        .product-card::before,
        .order-panel::before {
            content: "";
            position: absolute;
            inset: 0 auto auto 0;
            width: 100%;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(243, 215, 122, 0.7), transparent);
        }

        .hero-title,
        .section-title,
        .card-title {
            margin: 18px 0 12px;
            font-family: "Playfair Display", serif;
            line-height: 1.08;
            letter-spacing: 0.02em;
        }

        .hero-title {
            font-size: clamp(2.4rem, 11vw, 4.7rem);
        }

        .hero-copy,
        .section-copy,
        .order-copy {
            margin: 0;
            color: var(--muted);
            line-height: 1.8;
            font-size: 0.98rem;
        }

        .hero-grid {
            display: grid;
            gap: 12px;
            margin-top: 24px;
        }

        .hero-pill {
            padding: 14px 16px;
            border-radius: var(--radius-md);
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.05);
        }

        .hero-pill strong {
            display: block;
            color: var(--gold-strong);
            font-size: 0.82rem;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-bottom: 6px;
        }

        .hero-pill span {
            color: var(--text);
            font-size: 0.95rem;
        }

        .cta-group {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 28px;
        }

        .button {
            appearance: none;
            border: none;
            border-radius: 999px;
            padding: 15px 24px;
            font-family: inherit;
            font-size: 0.96rem;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
        }

        .button-primary {
            color: #1a1301;
            background: linear-gradient(135deg, var(--gold-strong), var(--gold));
            box-shadow: 0 16px 28px rgba(212, 175, 55, 0.25);
        }

        .button-secondary {
            color: var(--text);
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.08);
        }

        .button:hover,
        .product-card:hover,
        .floating-whatsapp:hover {
            transform: translateY(-2px);
        }

        .collection {
            margin-top: 10px;
            transition: max-height 0.8s ease, opacity 0.55s ease, transform 0.55s ease, margin-top 0.55s ease;
        }

        .collection.is-hidden {
            max-height: 0;
            margin-top: 0;
            opacity: 0;
            overflow: hidden;
            pointer-events: none;
            transform: translateY(26px);
        }

        .collection.is-visible {
            max-height: 2400px;
            opacity: 1;
            transform: translateY(0);
        }

        .section-header {
            margin-bottom: 18px;
        }

        .section-title {
            font-size: clamp(2rem, 8vw, 3rem);
        }

        .cards {
            display: grid;
            gap: 16px;
        }

        .product-card {
            padding: 22px;
            border-radius: var(--radius-lg);
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0.03)),
                linear-gradient(180deg, rgba(12, 11, 9, 0.98), rgba(12, 12, 12, 0.96));
            transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
        }

        .product-card:hover {
            border-color: rgba(243, 215, 122, 0.4);
            box-shadow: 0 20px 44px rgba(0, 0, 0, 0.38);
        }

        .card-head {
            display: grid;
            gap: 14px;
        }

        .card-title {
            margin-top: 14px;
            font-size: 1.8rem;
        }

        .badge {
            display: inline-flex;
            width: fit-content;
            padding: 7px 12px;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 600;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            color: var(--gold-strong);
            background: rgba(212, 175, 55, 0.09);
            border: 1px solid rgba(212, 175, 55, 0.22);
        }

        .price-box {
            padding: 16px;
            border-radius: 20px;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.05);
        }

        .price-box span {
            display: block;
            color: var(--muted);
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            margin-bottom: 8px;
        }

        .price-box strong {
            font-size: 1.55rem;
            color: var(--gold-strong);
            font-family: "Playfair Display", serif;
        }

        .detail-row {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 18px;
        }

        .detail-chip {
            padding: 10px 14px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.05);
            color: var(--muted);
            font-size: 0.88rem;
        }

        .input-group {
            margin-top: 22px;
        }

        .input-group label {
            display: block;
            margin-bottom: 10px;
            color: var(--text);
            font-size: 0.94rem;
            font-weight: 500;
        }

        .quantity-input {
            width: 100%;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 18px;
            padding: 14px 16px;
            background: rgba(255, 255, 255, 0.05);
            color: var(--text);
            font-size: 1rem;
            font-family: inherit;
            outline: none;
            transition: border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
        }

        .quantity-input:focus {
            border-color: rgba(243, 215, 122, 0.6);
            box-shadow: 0 0 0 4px rgba(212, 175, 55, 0.14);
            background: rgba(255, 255, 255, 0.07);
        }

        .card-total {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
            margin-top: 18px;
            padding: 16px 18px;
            border-radius: 20px;
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.03));
            border: 1px solid rgba(212, 175, 55, 0.16);
        }

        .card-total span {
            color: var(--muted);
            font-size: 0.9rem;
        }

        .card-total strong {
            color: var(--gold-strong);
            font-size: 1.3rem;
            font-family: "Playfair Display", serif;
            white-space: nowrap;
        }

        .order-panel {
            display: grid;
            gap: 14px;
            margin-top: 18px;
            padding: 24px;
            border-radius: var(--radius-xl);
            background:
                linear-gradient(180deg, rgba(212, 175, 55, 0.08), rgba(255, 255, 255, 0.03)),
                rgba(12, 11, 9, 0.95);
        }

        .order-title {
            margin: 16px 0 8px;
            font-family: "Playfair Display", serif;
            font-size: clamp(1.8rem, 7vw, 2.6rem);
        }

        .order-total {
            color: var(--gold-strong);
            font-family: "Playfair Display", serif;
            font-size: clamp(2.5rem, 11vw, 4rem);
            line-height: 1;
            text-shadow: 0 10px 28px rgba(212, 175, 55, 0.14);
        }

        .floating-whatsapp {
            position: fixed;
            left: 14px;
            right: 14px;
            bottom: calc(14px + env(safe-area-inset-bottom));
            z-index: 20;
            display: grid;
            gap: 4px;
            padding: 16px 22px;
            border-radius: 22px;
            background: linear-gradient(135deg, var(--gold-strong), var(--gold));
            color: #1b1401;
            text-align: center;
            font-weight: 700;
            box-shadow: 0 18px 34px rgba(212, 175, 55, 0.24);
            border: 1px solid rgba(255, 255, 255, 0.32);
            transition: transform 0.25s ease, box-shadow 0.25s ease;
        }

        .floating-whatsapp small {
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            opacity: 0.72;
        }

        .floating-whatsapp span {
            font-size: 1rem;
        }

        @keyframes fadeInScale {
            from {
                opacity: 0;
                transform: translateY(22px) scale(0.98);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        @media (min-width: 760px) {
            main {
                max-width: 1180px;
                margin: 0 auto;
                padding: 32px 24px 132px;
            }

            .hero-card {
                padding: 40px;
            }

            .hero-grid {
                grid-template-columns: repeat(3, minmax(0, 1fr));
            }

            .cards {
                grid-template-columns: repeat(3, minmax(0, 1fr));
            }

            .card-head {
                grid-template-columns: 1fr auto;
                align-items: start;
            }

            .order-panel {
                grid-template-columns: 1.2fr auto;
                align-items: center;
            }

            .floating-whatsapp {
                width: min(520px, calc(100vw - 40px));
                left: 50%;
                right: auto;
                transform: translateX(-50%);
            }

            .floating-whatsapp:hover {
                transform: translateX(-50%) translateY(-2px);
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *,
            *::before,
            *::after {
                animation: none !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }
        }
    </style>
</head>
<body>
    <div class="splash-screen" aria-hidden="true">
        <div class="splash-inner">
            <span class="splash-label">Atelier de Bordados</span>
            <h1 class="splash-title">Carla Bordados</h1>
            <p class="splash-copy">
                Toalhas bordadas com carinho, elegancia e perfeicao em cada detalhe.
            </p>
        </div>
    </div>

    <main>
        <section class="hero" aria-labelledby="hero-title">
            <div class="hero-card">
                <span class="eyebrow">Luxo, delicadeza e cuidado</span>
                <h1 class="hero-title" id="hero-title">
                    Toalhas bordadas para encantar em todos os momentos.
                </h1>
                <p class="hero-copy">
                    Descubra uma selecao especial de pecas feitas para unir charme,
                    acabamento refinado e a beleza de um bordado que valoriza cada detalhe.
                </p>

                <div class="hero-grid" aria-label="Destaques da loja">
                    <div class="hero-pill">
                        <strong>Acabamento premium</strong>
                        <span>Texturas suaves com visual sofisticado e elegante.</span>
                    </div>
                    <div class="hero-pill">
                        <strong>Bordado incluso</strong>
                        <span>Cada toalha ja acompanha o cuidado artesanal no detalhe.</span>
                    </div>
                    <div class="hero-pill">
                        <strong>Feito com carinho</strong>
                        <span>Uma apresentacao pensada para presentear e impressionar.</span>
                    </div>
                </div>

                <div class="cta-group">
                    <button class="button button-primary" id="showCollectionBtn" type="button">
                        Ver Toalhas
                    </button>
                    <a class="button button-secondary" href="#pedido-total">
                        Ver Total do Pedido
                    </a>
                </div>
            </div>
        </section>

        <section class="collection is-hidden" id="colecao" aria-labelledby="collection-title">
            <div class="section-header">
                <span class="eyebrow">Colecao exclusiva</span>
                <h2 class="section-title" id="collection-title">Escolha suas toalhas favoritas</h2>
                <p class="section-copy">
                    Informe a quantidade desejada em cada card e acompanhe os totais
                    automaticamente com uma experiencia leve, clara e elegante.
                </p>
            </div>

            <div class="cards">
                {% for towel in towels %}
                <article class="product-card" data-card data-price="{{ '%.2f'|format(towel.price) }}">
                    <div class="card-head">
                        <div>
                            <span class="badge">{{ towel.details }}</span>
                            <h3 class="card-title">{{ towel.name }}</h3>
                        </div>

                        <div class="price-box" aria-label="Preco unitario">
                            <span>Preco</span>
                            <strong>{{ towel.price_label }}</strong>
                        </div>
                    </div>

                    <div class="detail-row">
                        <span class="detail-chip">Tamanho {{ towel.size }}</span>
                        <span class="detail-chip">Bordado incluso</span>
                    </div>

                    <div class="input-group">
                        <label for="qty-{{ loop.index }}">Quantidade desejada</label>
                        <input
                            class="quantity-input"
                            id="qty-{{ loop.index }}"
                            type="number"
                            min="0"
                            step="1"
                            value="0"
                            inputmode="numeric"
                            data-quantity
                        >
                    </div>

                    <div class="card-total" aria-live="polite">
                        <span>Total desta toalha</span>
                        <strong data-item-total>R$ 0,00</strong>
                    </div>
                </article>
                {% endfor %}
            </div>

            <section class="order-panel" id="pedido-total" aria-labelledby="total-title">
                <div>
                    <span class="eyebrow">Resumo do pedido</span>
                    <h2 class="order-title" id="total-title">Valor Total do Pedido</h2>
                    <p class="order-copy">
                        A soma final e atualizada em tempo real conforme as quantidades
                        escolhidas para cada tipo de toalha.
                    </p>
                </div>

                <div class="order-total" data-grand-total aria-live="polite">R$ 0,00</div>
            </section>
        </section>
    </main>

    <a
        class="floating-whatsapp"
        href="{{ whatsapp_url }}"
        target="_blank"
        rel="noopener noreferrer"
        aria-label="Fazer pedido pelo WhatsApp"
    >
        <small>Atendimento direto</small>
        <span>Fazer Pedido pelo WhatsApp</span>
    </a>

    <script>
        const splashDuration = 3600;
        const body = document.body;
        const collection = document.getElementById("colecao");
        const showCollectionBtn = document.getElementById("showCollectionBtn");
        const cards = document.querySelectorAll("[data-card]");
        const grandTotalElement = document.querySelector("[data-grand-total]");
        const currencyFormatter = new Intl.NumberFormat("pt-BR", {
            style: "currency",
            currency: "BRL"
        });

        // Libera o conteudo principal depois da abertura animada.
        window.addEventListener("load", () => {
            window.setTimeout(() => {
                body.classList.add("ready");
            }, splashDuration);
        });

        // Exibe a vitrine sob demanda e leva o usuario ate a secao.
        function revealCollection() {
            if (!collection.classList.contains("is-visible")) {
                collection.classList.remove("is-hidden");
                collection.classList.add("is-visible");
            }

            collection.scrollIntoView({
                behavior: body.classList.contains("ready") ? "smooth" : "auto",
                block: "start"
            });
        }

        showCollectionBtn.addEventListener("click", revealCollection);

        // Atualiza os totais por item e o total geral sempre que a quantidade muda.
        function updateTotals() {
            let grandTotal = 0;

            cards.forEach((card) => {
                const input = card.querySelector("[data-quantity]");
                const itemTotalElement = card.querySelector("[data-item-total]");
                const unitPrice = Number(card.dataset.price);
                const quantity = Math.max(0, parseInt(input.value, 10) || 0);
                const itemTotal = quantity * unitPrice;

                if (input.value !== String(quantity)) {
                    input.value = quantity;
                }

                grandTotal += itemTotal;
                itemTotalElement.textContent = currencyFormatter.format(itemTotal);
            });

            grandTotalElement.textContent = currencyFormatter.format(grandTotal);
        }

        cards.forEach((card) => {
            const input = card.querySelector("[data-quantity]");
            input.addEventListener("input", updateTotals);
            input.addEventListener("change", updateTotals);
        });

        updateTotals();
    </script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        TEMPLATE,
        towels=TOWELS,
        whatsapp_url=WHATSAPP_URL,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
