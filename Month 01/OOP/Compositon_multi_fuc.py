from functools import reduce

def composite_fun(*funcs):
    def compose(f, g):
        return lambda x: f(g(x))
    return reduce(compose, funcs, lambda x: x)

def add(x):
    return x + 2

def mul(x):
    return x * 2

def sub(x):
    return x - 2

composed_fn = composite_fun(mul, sub, add)
res = composed_fn(5)
print(res)