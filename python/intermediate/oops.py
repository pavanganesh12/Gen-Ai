# ─────────────────────────────────────────────
#  OBJECT-ORIENTED PROGRAMMING (OOP)
# ─────────────────────────────────────────────

# ── Class & Instance ─────────────────────────
class Animal:
    # Class variable (shared by all instances)
    kingdom = "Animalia"

    def __init__(self, name, sound):
        # Instance variables
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}"

    def __repr__(self):
        return f"Animal(name={self.name!r})"

    def __str__(self):
        return self.name


dog = Animal("Dog", "Woof")
cat = Animal("Cat", "Meow")

print(dog.speak())
print(cat.speak())
print(repr(dog))
print(str(dog))
print(Animal.kingdom)        # class variable
print(dog.kingdom)           # also accessible on instance


# ── Inheritance ──────────────────────────────
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Woof")   # call parent __init__
        self.breed = breed

    def fetch(self, item):
        return f"{self.name} fetches the {item}!"

    def speak(self):                     # method override
        return f"{self.name} barks: Woof Woof!"


rex = Dog("Rex", "Labrador")
print(rex.speak())
print(rex.fetch("ball"))
print(isinstance(rex, Dog))      # True
print(isinstance(rex, Animal))   # True — inherits


# ── Multiple Inheritance ──────────────────────
class Flyable:
    def fly(self):
        return f"{self.name} is flying"

class SwimmingAnimal(Animal):
    def swim(self):
        return f"{self.name} is swimming"

class Duck(SwimmingAnimal, Flyable):
    def __init__(self, name):
        super().__init__(name, "Quack")

duck = Duck("Donald")
print(duck.speak())
print(duck.swim())
print(duck.fly())
print(Duck.__mro__)   # Method Resolution Order


# ── Encapsulation ─────────────────────────────
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance      # protected (convention)
        self.__pin = "1234"          # private (name-mangled)

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

    def deposit(self, amount):
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        return self._balance


acc = BankAccount("Alice", 1000)
print(acc.balance)
acc.deposit(500)
print(acc.balance)
acc.balance = 2000    # uses setter
print(acc.balance)
# acc.__pin             # AttributeError
# acc._BankAccount__pin # name mangling — accessible but discouraged


# ── Class methods & Static methods ───────────
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        return cls((f - 32) * 5 / 9)

    @staticmethod
    def is_freezing(celsius):
        return celsius <= 0

    def __repr__(self):
        return f"{self.celsius:.1f}°C"


t1 = Temperature(100)
t2 = Temperature.from_fahrenheit(212)
print(t1, t2)
print(Temperature.is_freezing(-5))


# ── Abstract class ────────────────────────────
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        return f"Area={self.area():.2f}, Perimeter={self.perimeter():.2f}"

class Circle(Shape):
    import math
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2

    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

    def perimeter(self):
        return 2 * (self.w + self.h)


shapes = [Circle(5), Rectangle(4, 6)]
for shape in shapes:
    print(shape.describe())


# ── Dunder / Magic methods ────────────────────
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __len__(self):
        return 2

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)
print(v1 * 3)
print(len(v1))
print(v1 == Vector(1, 2))


# ── Dataclass (Python 3.7+) ───────────────────
from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    tags: list = field(default_factory=list)

    def discounted(self, pct):
        return self.price * (1 - pct / 100)

p = Product("Laptop", 999.99, ["electronics", "sale"])
print(p)
print(p.discounted(10))
