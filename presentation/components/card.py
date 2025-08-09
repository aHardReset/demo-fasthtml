from domain.models.card import Card
from fasthtml.common import Div

def card_html(card: Card):
    return Div(
        Div(card.name, cls="card-name"),
        Div(f"ATK: {card.attack_points}  DEF: {card.defense_points}", cls="card-stats"),
        Div(style=f"background-image:url({card.image_url});", cls="card-image"),
        cls="pokemon-card"
    )