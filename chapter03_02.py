#Chapter03-2

str1 = "I am Python"
str2 = 'Python'
str3 = """How are you?"""
str4 = '''Thank you'''

print(type(str1), type(str2), type(str3), type(str4))
print(len(str1), len(str2), len(str3), len(str4))

#空欄
str1_t1 = ''
str2_t2 = str()

print(type(str1_t1), len(str1_t1))
print(type(str2_t2), len(str2_t2))

# escape
# I'm Boy

print("I'm Boy")
print('I\'m Boy')

print('a \t b')
print('a \n b')
print('a \"\" b')

escape_str1 = "Do you have a \"retro games\"?"
print(escape_str1)
escape_str2 = 'What\'s on TV?'
print(escape_str2)

t_s1 = "Click \t Start!"
t_s2 = "New Line \n Check"

print(t_s1)
print(t_s2)
print()

# Raw String
raw_s = r'D:\python\test'
print(raw_s)
print()

# Multiline
multi_str = \
"""
asiojrijqwiorjqwiojrioqw
jrioqwjiorsalnjnfqor
nwuiqornuiwrnhuirqw"""

print(multi_str)

str_o1 = "python"
str_o2 = "Aplle"
str_o3 = "How are you doing"
str_o4 = "Seoul Daejeon Busan Jinju"

print(str_o1 * 3)
print(str_o1 + str_o2)
print('y' in str_o1)
print('n' in str_o1)
print('P' not in str_o2)

print(str(66), type(str(66)))
print(str(10.1))
print(str(True), type(str(True)))

# upper, isalnum, startwith, count, endswith, isalpha...
print("Capitalize : ", str_o1.capitalize())
print("endswith : ", str_o2.endswith("e"))
print("replace : ", str_o1.replace("thon", " Good"))
print("sorted : ", sorted(str_o1))
print("split : ", str_o4.split(' '))

im_str = "Good Boy"

print(dir(im_str)) # __iter__

for i  in im_str:
    print(i)

# slicing
str_s1 = "Nice Python"

# slicing practice
print(str_s1[0:3]) # 0 ~ 2
print(str_s1[5:]) # [5:11] 5 ~ 11
print(str_s1[:len(str_s1)]) # str_s1[:11]
print(str_s1[:len(str_s1)-1]) # str_s1[:10]
print(str_s1[1:9:2]) # iePt
print(str_s1[-5:]) # ython
print(str_s1[1:-2]) # ice Pyth
print(str_s1[::2]) # Nc yhn
print(str_s1[::-1]) # nohtyP eciN

# ASCI Code
a = 'z'
print(ord(a)) 
print(chr(122))