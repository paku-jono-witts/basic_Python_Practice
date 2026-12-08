# Chapter05-1
# Python関数の重要性
# Python Lambda

# 関数正義方法
#def function_name(parameter):
#   code

# ex1
def first_func(w):
    print("Hello, ", w)

word = "Goodboy"

first_func(word)

# ex2
def return_func(w1):
    value = "Hello, ", str(w1) 
    return value

x = return_func('Goodboy2')
print(x)

# ex3

def func_mul(x):
    y1 = x * 10
    y2 = x * 20
    y3 = x * 30
    return y1, y2, y3

x, y, z = func_mul(10)

print(x, y, z)

# Tuple return
def func_mul2(x):
    y1 = x * 10
    y2 = x * 20
    y3 = x * 30
    return (y1, y2, y3)

q = func_mul2(20)
print(type(q), q, list(q))

# List return
def func_mul3(x):
    y1 = x * 10
    y2 = x * 20
    y3 = x * 30
    return [y1, y2, y3]

a = func_mul3(30)
print(type(a), a, set(a))


# Dictionary return
def func_mul4(x):
    y1 = x * 10
    y2 = x * 20
    y3 = x * 30
    return {'v1' : y1, 'v2' : y2, 'v3' : y3}

d = func_mul4(50)
print(type(d), d)

print()

# 重要
# *args, **kwargs

# *args(Unpacking) tuple
def args_func(*args): # 媒介変数名は自由
    for i, v in enumerate(args):
        print('Result : {}'.format(i), v)
    print('------')

args_func('Lee')
args_func('Lee', 'Park')
args_func('Lee', 'Park', 'Kim')

# **kwargs(Unpacking) dictionary
def kwargs_func(**kwargs): # 媒介変数名は自由
    for v in kwargs.keys():
        print("{}".format(v), kwargs[v])
    print("-----")

kwargs_func(name1='Lee')
kwargs_func(name1='Lee', name2='Park')
kwargs_func(name1='Lee', name2='Park', name3='Cho')

# arg, *args, **kwargs
def example(args_1, args_2, *args, **kwargs):
    print(args_1, args_2, args, kwargs)

example(10, 20, 'Lee', 'Kim', 'Park', age1=20, age2=30, age=40)

print()

# ネスト関数
def nested_func(num):
    def func_in_func(num):
        print(num)
    print("In func")
    func_in_func(num + 100)

nested_func(100)

print()

# lambda ex
# メモリーの節約,コード簡潔
#　関数は客体作り　→　リソース(メモリー)
# lambdaは即時実行関数(Heap)　→　メモリー初期化
# 多く使う時は逆に悪い

# def mul_func(x, y):
#     return x + y

# lambda x, y: x * y

# 一般的関数 →　変数
def mul_func(x, y):
    return x * y

q = mul_func(10,50)
print(q)

print(mul_func(10,50))

mul_func_var = mul_func
print(mul_func_var(20,50))

# lambda関数
lambda_mul_func = lambda x,y:x*y
print(lambda_mul_func(50,50))

def func_final(x, y, func):
    print(x * y * func(100, 100))

func_final(10, 20, lambda x, y : x * y)
