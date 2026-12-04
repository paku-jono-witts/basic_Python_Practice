# Chapter02-1
# Python 完全基礎
# Printの使い方

print('Python Start!')
print("Python Start")
print()
print('''Python Start''')
print("""Python Start""")

print()

# seprerator Option
print('P', 'Y', 'T', 'H', 'O', 'N', sep='')
print('010', '1234', '5678', sep='-')
print('python', 'google.com', sep='@')

print()

# end Option
print('Welcome To', end=' ')
print('IT News', end=' ')
print('web Site')
print()

# File Option
import sys
print('Learn Python', file=sys.stdout)
print()

# format 使用(d : 3, s : 'python', f : 3.14)
print('%s %s' % ('one', 'two'))
print('{} {}'.format('one', '2'))
print('{1} {0}'.format('one', 'two'))
print()

# %s
print('%10s' % 'nice')
print('{:>10}'.format('nice'))

print('%-10s' % 'nice')
print('{:10}'.format('nice'))

print('{:_>10}'.format('nice'))
print('{:^10}'.format('nice'))

print('%.5s' % ('nice'))
print('%.5s' % ('pythonstudy'))
print('%.3s' % ('pythonstudy'))
print('{:10.5}'.format('pythonstudy'))

# %d
print('%d %d' % (1, 2))
print('{} {}'.format(1, 2))

print('%4d' % (42))
print('{:4d}'.format(42))

# %f
print('%f' %(3.1414141423))
print('%1.18f' %(3.1414141423))
print('{:f}'.format(3.1414141423))

print('%06.2f' % (3.1414141423))
print('{:06.2f}'.format(3.1414141423))

print()





