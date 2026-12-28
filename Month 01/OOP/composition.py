# function to compose two functions (f ∘ g)(x) = f(g(x))
def compose(f, g):
    return lambda x: f(g(x))

# function to add 2 to a number
def add(x):
    return x + 2

# function to multiply a number by 2
def mul(x):
    return x * 2

# composite function
composed = compose(mul, add)
res = composed(5)
print(res)