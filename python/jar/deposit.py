class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity

    def __str__(self):
        return "🍪"

    def deposit(self, n):
        if n > 12:
            raise ValueError("Too much cookies for the jar")
        self.n =  n
        return self.n

cookies = Jar()
cookies.deposit(3)
print(cookies)
