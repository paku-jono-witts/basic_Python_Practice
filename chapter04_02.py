# Chapter04_2
# For

# for in <collection>
#      <loop body>

for v1 in range(10): # 0 ~ 9
    print('v1 is : ', v1)

print()

for v2 in range(1, 11): # 1 ~ 10
    print('v2 is : ', v2)

print()


for v3 in range(1, 11, 2):
    print('v3 is : ', v3)

print()

# 1 ~ 1000 sum
sum1 = 0

for v4 in range(1,1001):
    sum1 += v4

print('1 ~ 1000 Sum : ', sum1)

print('1 ~ 1000 Sum : ', sum(range(1, 1001)))

print('1 ~ 1000 4의 배수의 합 : ', sum(range(4,1001, 4)))

# Iterables
# range, reversed, enumerate, filter, map, zip

# ex1
names = ['Kim', 'Park', 'Cho', 'Lee', 'Choi', 'Yoo']
for n in names:
    print('You are : ', n)

# ex2
lotto_number = [11, 19, 21, 28, 36, 37]

for n in lotto_number:
    print('Current number : ', n)

# ex3
word = "Beautiful"

for s in word:
    print('word : ', s)

# ex4
my_info = {
    "Name": "Lee",
    "Age" : 33,
    "City" : "Tokyo"
}

for key in my_info:
    print('key : ', my_info[key])

for v in my_info.values():
    print('value : ', v)

# ex5
name = 'FineAppLE'

for n in name:
    if n.isupper():
        print(n)
    else:
        print(n.upper())

# break

number = [14, 3, 4, 7, 10, 24, 17, 2, 33, 15, 34, 16, 38]

for i in number:
    if i == 34:
        print('Found : 34 !')
        break
    else:
        print('Not found : ', i)

print()

#continue

lt = ["1", 2, 5, True, 4.3, complex(4)]

for v in lt:
    if type(v) is bool:
        continue
    print("current type : ", v, type(v))
    print("multiply by 2", v * 3)

# for - else

number = [14, 3, 4, 7, 10, 24, 17, 2, 33, 15, 34, 16, 38]

for num in number:
    if num == 24:
        print("Found : 24")
        break
else:
    print("Not Found : 24")

# 99

for i in range(2,10):
    print(i, " 단")
    for j in range(1,10):
        print(i, " * ", j, " = ", i * j)
    print()

# ex
name2 = 'Aceman'

print('Reversed', reversed(name2))
print('List', list(reversed(name2)))
print('Tuple', tuple(reversed(name2)))
print('Set', set(reversed(name2)))
