class Player:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __add__(self, other):                       # Overloads '+'
        return self.score + other.score

    def __gt__(self, other):                        # Overloads '>'
        return self.score > other.score


p1 = Player(input("Player 1 Name: "), int(input("Player 1 Score: ")))
p2 = Player(input("Player 2 Name: "), int(input("Player 2 Score: ")))

print("Combined Team Score (p1 + p2):", p1 + p2)
print("Did Player 1 beat Player 2? (p1 > p2):", p1 > p2)