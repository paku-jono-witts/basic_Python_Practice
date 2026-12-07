#chapter 03_05
#Dictionary
#最も多く使用
#Dictionary資料(順番 X, Key 中腹 X, 修正 O, 削除 O)

#宣言
a = {'name' : 'Kim', 'phone' : '080-3333-7777', 'birth' : '000505'}
# KeyとValueの組み合わせ

b = {0 : 'Hello World'}
# Keyは数字も可能

c = {'arr' : [1, 2, 3, 4]}
# ValueはList型も可能

d = {
    'Name' : 'Niceman',
    'City' : 'Tokyo',
    'Age' : 31,
    'Grade' : 'A',
    'Status' : True
}
# 内容が長いときはこのような形で作ってもOK

e = dict([
    ('Name' , 'Niceman'),
    ('City' , 'Tokyo'),
    ('Age' , 31),
    ('Grade', 'A'),
    ('Status', True)
])
#  このような形でも作れる1

f = dict(
    Name = 'Niceman',
    City = 'Tokyo',
    Age = 31,
    Grade = 'A',
    Status = True
)
#  このような形でも作れる2

print('a - ', type(a), a)
print('b - ', type(b), b)
print('c - ', type(c), c)
print('d - ', type(d), d)
print('e - ', type(e), e)
print('f - ', type(f), f)
print()

# 出力
print('a - ', a['name'])
print('a - ', a.get('name'))
print()
# どっちもKeyに当たるValueを
# 探すがもしそのKeyが違うと上はError
# 下はNoneを出す
# get()を使うほうが安全

print('b - ', b[0])
print('b - ', b.get(0))
print()

print('c - ', c['arr'])
print('c - ', c.get('arr'))
print()

print('f - ', f.get('City'))
print('f - ', f.get('Age'))
print()

# Dictionary 追加
a['address'] = 'seoul'
print('a - ', a)
a['rank'] = [1,2,3]
print('a - ', a)
print()

print('a - ', len(a))
print('b - ', len(b))
print('c - ', len(c))
print('d - ', len(d))
print('e - ', len(e))
print('f - ', len(f))

# dict_keys, dict_values, cit_items : 反復文(__iter__)でもOK

print('a - ', a.keys())
print('b - ', b.keys())
print('c - ', c.keys())
print('d - ', d.keys())

print('a - ', list(a.keys()))
print()

print('a - ', a.values())
print('b - ', b.values())
print('c - ', c.values())

print('a - ', list(a.values()))
print('b - ', list(b.values()))
print()

print('a - ', a.items())
print('b - ', b.items())
print('c - ', c.items())

print()
print('a - ', list(a.items()))
print('b - ', list(b.items()))
print()

print('a - ', a.pop('name'))
print('a - ', a)
print('c - ', c.pop('arr'))
print('c - ', c)
print()

print('f - ', f.popitem())
print('f - ', f)

print('f - ', f.popitem())
print('f - ', f)

print('f - ', f.popitem())
print('f - ', f)
print()

print('a - ', 'birth' in a)
print('a - ', 'City' in d)

# 修正 & 追加
a['test'] = 'test_dict'
print('a - ', a)

a['address'] = 'dj'
print('a - ', a)

a.update(birth = '910904')
print('a - ', a)
temp = {'address' : 'Busan'}
a.update(temp)
print('a - ', a)
