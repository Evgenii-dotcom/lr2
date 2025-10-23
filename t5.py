class Person:    
    def __init__(self, name, age):
        self._name = name
        self._age = age
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise ValueError("Имя должно быть непустой строкой")
        self._name = value.strip()
    
    @property
    def age(self):
          return self._age
    
    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value < 0 or value > 150:
            raise ValueError("Возраст должен быть целым числом от 0 до 150")
        self._age = value
    
    def __str__(self):
        return f"Person: {self.name}, {self.age} лет"


class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        self._celsius = value
    
    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32
    
    @property
    def kelvin(self):
        return self._celsius + 273.15

person = Person("Иван", 25)
print(person)   
person.name = "Петр"
person.age = 30
print(person)

print("\n")

temp = Temperature(25)
print(f"{temp.celsius}°C = {temp.fahrenheit:.1f}°F = {temp.kelvin:.1f}K")