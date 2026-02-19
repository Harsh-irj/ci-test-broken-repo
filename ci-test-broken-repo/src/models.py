class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = "twenty"   

    def is_adult(self):
        return self.age >= 18
