def add(a, b):
    return a + b

print(add(10, 30))

# dunder = double underscore
# Everything is object in Python

class Number:
    def __init__(self, value):
        self.value = value
    
    def __add__(self, other):
        return self.value + other.value
    
