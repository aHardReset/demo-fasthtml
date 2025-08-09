
from fasthtml.common import Div, Button, fast_app
from domain.models.card import Card
from presentation.components.card import card_html

app, rt = fast_app()
c1 = Card("Draco", 8, 6, "draco.png")
c2 = Card("Aqua", 5, 7, "aqua.png")

@rt("/")
def page():
    return Div(
        Div(card_html(c1), card_html(c2), cls="card-container"),
        Div(
            Button("Attack", hx_post="/attack", hx_swap="innerHTML", hx_target="#result"),
            id="attack-btn"
        ),
        Div("", id="result"),
        cls="game-container"
    )

@rt("/attack", methods=["POST"])
def attack():
    print(vars(c1))
    result = c1.attack(c2)
    return Div(result, cls="battle-result")
