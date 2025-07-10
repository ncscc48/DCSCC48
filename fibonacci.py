# Simple Fibonacci program in Python

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=' ')
        a, b = b, a + b

# Change this value to generate more terms
terms = 10
fibonacci(terms)