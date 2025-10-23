class Counter:  
    def __init__(self, initial_value=0):
        self._value = initial_value 

    def increment(self, step=1):
        self._value += step
        return self._value  

    def decrement(self, step=1):
        self._value -= step
        return self._value  

    def reset(self):
        self._value = 0
        return self._value

    def get_value(self):
        return self._value 

    def __str__(self):
        return f"Текущее значение: {self._value}"


counter = Counter()
counter.increment()
counter.increment(3)
print(counter)
counter.decrement(2)
print(counter)
counter.reset()
print(counter)

