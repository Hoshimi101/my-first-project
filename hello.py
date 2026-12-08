class Speaker:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Привет, {self.name}..."

    def goodbye(self):
        return f"Прощай, {self.name}!"