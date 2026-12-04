
x = 50
y = 100
text = 308276568
n = 'Lee'

# 出力1
ex1 = 'n = %s, s =  %s, sum = %d' % (n, text, (x + y))
print(ex1)

# 出力2
ex2 = 'n = {n}, s = {s}, sum = {sum}'.format(n = n, s= text, sum = x + y)
print(ex2)

# 出力3
ex3 = f'n = {n}, s = {text}, sum = {x + y}'
print(ex3)

m = 10000000000
print(f'm : {m:,}')

print()

#　整列
# ^ : 中, < : 右 , > : 左

t = 20

print(f"t : {t : 10}")
print(f"t center : {t :^10}")
print(f"t left : {t :<10}")
print(f"t right : {t :>10}")

print()
print(f"t center : {t :-^10}")
print(f"t center : {t :#^10}")