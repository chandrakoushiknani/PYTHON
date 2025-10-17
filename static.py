class Aditya:
    @staticmethod
    def sum(a, b):
        print('Sum:', a + b)

    @staticmethod
    def sub(a, b):
        print('Subtraction:', a - b)

    @staticmethod
    def avg(a, b):
        print('Average:', (a + b) / 2)

# Example usage
x = int(input('Enter first number: '))
y = int(input('Enter second number: '))

Aditya.sum(x, y)
Aditya.sub(x, y)
Aditya.avg(x, y)