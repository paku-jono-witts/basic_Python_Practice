#chapter03_6
#Set
#Set (順番 X, 重複 X)

#　宣言
a = set()
b = set([1, 2, 3, 4, 4, 4])
c = set([1, 4, 2, 6])
d = set([1, 2, 'Pen', 'Cap', 'Plate'])
e = {'foo', 'bar', 'baz', 'foo', 'qux'}
f = {42, 'foo', (1, 2, 3), 3.141592}

print('a - ', type(a), a)
print('b - ', type(b), b)
print('c - ', type(c), c)
print('d - ', type(d), d)
print('e - ', type(e), e)
print('f - ', type(f), f)
print()

# Tuple 変換(set -> tuple)
t = tuple(b)
print('t - ', type(t), t)
print('t - ', t[0], t[1:3])
print()

# List 変換(set -> list)
l = list(c)
l2 = list(e)

print('l - ', l)
print('l2 - ', l2)
print()

# 長さ
print(len(a))
print(len(b))
print(len(c))
print(len(d))
print(len(e))
print(len(f))
print()

# 活用
s1 = set([1, 2, 3, 4, 5, 6])
s2 = set([4, 5, 6, 7, 8, 9])

print('s1 & s2 : ', s1 & s2) # {4, 5, 6}
print('s1 & s2 : ', s1.intersection(s2)) # {4, 5, 6}

print('s1 | s2 : ', s1 | s2)
print('s1 | s2 : ', s1.union(s2))
# {1, 2, 3, 4, 5, 6, 7, 8, 9}

print('s1 - s2 : ', s1 - s2)
print('s1 - s2 : ', s1.difference(s2))
# {1, 2, 3}

# 重複確認
print('s1 & s2 : ', s1.isdisjoint(s2))
# 重複があったらFalse,　なかったらTrue

# 部分集合確認
print('subset : ', s1.issubset(s2))
print('superset : ', s1.issuperset(s2))

# Data 追加 & 削除
s1 = set([1, 2, 3, 4])

s1.add(5)
print('s1 - ', s1)

s1.remove(2)
print('s1 - ', s1)

s1. discard(3)
print('s1 - ', s1)

s1.clear()
print('s1 - ', s1)
