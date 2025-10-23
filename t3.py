class SquareIterator:
    def __init__(self, n):
        self.n = n
        self.current = 0   

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.n:
            result = self.current ** 2
            self.current += 1
            return result
        else:
            raise StopIteration

class RangeIterator:   
    def __init__(self, start, end, step=1):
        self.start = start
        self.end = end
        self.step = step
        self.current = start 

    def __iter__(self):
        return self   

    def __next__(self):
        if (self.step > 0 and self.current < self.end) or (self.step < 0 and self.current > self.end):
            result = self.current
            self.current += self.step
            return result
        else:
            raise StopIteration


squares = SquareIterator(5)
print("Квадраты чисел:", list(squares))

renge_iterator = RangeIterator(1, 10)
print("RangeIterator: ", list(renge_iterator))