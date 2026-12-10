

num1 = float(input('1番目の数字を入力してください : '))
cho_oper = input('使用したい演算子を入力してください (+, -, *, /) : ')
num2 = float(input('2番目の数字を入力してください : '))
    
if cho_oper == '+':
    result = num1 + num2
elif cho_oper == '-':
    result = num1 - num2
elif cho_oper == '*':
    result = num1 * num2
elif cho_oper == '/':
    if num2 == 0:
        print('0で割ることはできません。')
        result = None
    else:
       result = num1 / num2
else:
    print(print('正しくない演算子です。'))
    result = None

if result is not None:
    print('計算結果 {}'.format(result),'です。')
