import random

class Mobility:
    def __init__(self):
        self.x = 0
        self.y = 0

    def update_position(self):
        self.x += random.uniform(-1, 1)
        self.y += random.uniform(-1, 1)
        return {"x": round(self.x, 2), "y": round(self.y, 2)}
