# python 完全基礎
# python 変数

# 基本 宣言
n = 700

print(n)
print(type(n))

# 同時 宣言
x = y = z = 700
print(x, y, z)

# 宣言
var = 75

# 再宣言
var = 'Change Value'

# 出力
print(var)
print(type(var))

# Object References

# Ex1)
print(300)
print(int(300))

# Ex2)
# n -> 777
n = 777

print(n, type(n))
print()

m = n
# m -> 777 <- n

print(m, n)
print(type(m), type(n))
print()

m = 400

print(m, n)
print(type(m), type(n))
print()

# id(identity) 確認　： Objectの固有値確認

m = 800
n = 655
l = 655

# nとlは同じObject参照
print(id(m))
print(id(n))
print(id(l))
print(id(m) == id(n))
print(id(l) == id(n))
print()

# 多様な変数宣言
# Camel Case : numberOfCollageGraduates -> Method
# Pascal Case : NumberOfCollageGraduates -> Class
# Snake Case : number_of_collage_graduates -> Variable

# 許可される変数宣言法
age = 1
Age = 2
aGe = 3
AGE = 4
a_g_e = 5
_age = 6
age_ = 7
_AGE_ = 8

# 予約語は変数名で不可能
# ex) class, for, asなど
