import sys

class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.size = 0


    def __str__(self):
        return f"🍪" * self.size

    def deposit(self, n):
        self.size +=n
        if self.size > self.capacity:
           raise ValueError("Too much cookies for the jar")
        return self.size

    def withdraw(self, n):
        if n > self.size:
            raise ValueError("No more cookies")
        self.size -= n
        return self.size

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, capacity):
        if capacity < 0:
            raise ValueError("Incorrect capacity")
        self._capacity = capacity

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
       self._size = size

def main():
    cookies = Jar()
    cookies.deposit(5)
    cookies.withdraw(4)
    print(cookies)

if __name__ == "__main__":
    main()


