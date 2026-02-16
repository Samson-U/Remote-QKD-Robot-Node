import random

class QKDInterface:
    def __init__(self):
        self.keys = 2000

    def consume_keys(self):
        self.keys -= random.randint(10, 50)
        return self.keys

    def get_key_count(self):
        return self.keys