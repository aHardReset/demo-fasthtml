class Card:
    def __init__(self, name, attack_points, defense, image_url):
        self.name = name
        self.attack_points = attack_points
        self.defense_points = defense
        self.image_url = image_url

    def attack(self, other):
        return f"{self.name} wins!" if self.attack_points > other.defense_points else f"{self.name} fails to overcome {other.name}!"