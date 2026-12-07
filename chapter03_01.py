#　数値型

# Data type
str1 = "Python"
bool = True
str2 = 'Anaconda'
float_v = 10.0 # 10 == 10.0
int_v = 7
list = [str1, str2]
dict = {
    "name" : "Machine Learning",
    "Version" : 2.0
}
tuple = (7, 8, 9)
set = {3, 5, 7}

# 出力
print(type(str1))
print(type(bool))
print(type(str2))
print(type(float_v))
print(type(int_v))
print(type(dict))
print(type(tuple))
print(type(set))
print()

# 数値型演算子
i = 77
i2 = -14
big_int = 77777777777777775555555555555

print(i)
print(i2)
print(big_int)
print()

f = 0.9999
f2 = 3.141592
f3 = -3.9
f4 = 3 / 9

print(f)
print(f2)
print(f3)
print(f4)
print()

i1 = 39
i2 = 939
big_int1 = 88888888888881244444444444444412
big_int2 = 1249412409128094812094812094801284
f1 = 1.234
f2 = 3.939

print(">>>>>+")
print("i1 + i2 = ", i1 + i2)
print("f1 + f2 = ", f1 + f2)
print("big_int1 + big_int2 = ", big_int1 + big_int2)
print()

print(">>>>>*")
print("i1 * i2 = ", i1 * i2)
print("f1 * f2 = ", f1 * f2)
print("big_int1 * big_int2 = ", big_int1 * big_int2)
print()

#型変換実習
a = 3. # 3.0 float
b = 6  # 6 int
c = .7 # 0.7 float
d = 12.7 # float

# タイプ出力

print(type(a), type(b), type(c), type(d))

#型変換
print(float(b))
print(int(c))
print(int(d))
print(int(True)) # True = 1, False = 0
print(float(False)) # float Flase = 0.0
print(complex(3))
print(complex('3')) # 文字型　→　数字型
print(complex(False))
print()

print(abs(-7))
x, y = divmod(100,8)
print(x,y)
print(pow(5,3), 5 ** 3)

# 外部 Module
import math

print(math.ceil(5.1)) # 5以上の数の中で最小の整数
print(math.pi)


