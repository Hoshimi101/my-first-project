class Speaker:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Привет, {self.name}..."

    def goodbye(self):
        return f"Прощай, {self.name}!"

def length(string):
    counter = 0
    for symbol in string:
        counter += 1
    return counter