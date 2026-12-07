# chapter04_01

# Tuple
# Listと比べて何が違うか
# Tuple資料(順番 O, 重複 O, 修正 X, 削除 X) 不変

#宣言

a = ()
b = (1,) 
# 内容が一つだったらint型になる、必ず後ろに','を付けて使用
# 二つ以上の場合は関係なくTupleに認識
print(type(a), type(b))

c = (11, 12, 13, 14)
d = (100, 1000, 'Ace', 'Base', 'Captine')
e = (100, 1000, ('Ace', 'Base', 'Captine'))

# indexing
print('>>>>>>>')
print('d - ', d[1])
print('d - ', d[0] + d[1] + d[1])
print('d - ', d[-1])
print('e - ', e[-1])
print('e - ', list(e[-1][1]))

# 修正X 確認
# d[0] = 1500 // error

# slicing
print('>>>>>>>')
print('d - ', d[0:3])
print('d - ', d[2:])
print('e - ', e[2][1:3])

# Tuple calculrator
print('>>>>>>>>>')
print('c + d', c + d)
print('c * 3', c * 3)

a = (5, 2, 3, 1, 2)
print('a - ', a)
print('a - ', a.index(3))
print('a - ', a.count(2))

# Packing, Unpacking

# Packing
t = ('foo', 'bar', 'baz', 'qux')

print(t)
print(t[0])
print(t[-1])

# Unpacking
(x1, x2, x3, x4) = t

print(type(x1), type(x2), type(x3), type(x4))
print(x1, x2, x3, x4)

# Packing & Unpacking
t2 = 1, 2, 3 # Packing (Tupleは括弧なくてもOK)
t3 = 4, #Packing
x1, x2, x3 = t2 #Unpacking
x4, x5, x6 = 4, 5, 6 #Unpacking

print(t2)
print(t3)
print(x1, x2, x3)
print(x4, x5, x6)



