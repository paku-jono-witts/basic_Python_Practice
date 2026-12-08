# Chapter05_0
# 関数とは? : 完全関数,　基礎関数の説明
# Python 関数基礎

# 関数
# プログラマーが関数の名前を通じて正義後必要な時に呼び出す
# 反復しているコードを一回具現し再使用可能なコードの集合
#　関数具現　→　再使用,　ルーティン

# 種類
# 1.　媒介変数が必要な関数
# 2. 媒介変数が必要ではない関数
# 3. 結果を返還する関数 (Return)
# 4. 結果を返還しない関数

# ex 1 : 媒介変数が必要ではない関数　/ 返還(Return)なし

def function1():
    print('ex1 呼び出し')

# ex 2 : 媒介変数が必要な関数 / 返還(Return)なし

def function2(a, b):
    print('ex2 呼び出し', a, b)

# ex 3 : 結果を返還しない関数

def function3(x, y):
    print('ex3 呼び出し', x, y)

# ex 4 : 結果を返還する関数 (Return)

def function4(x, y):
    return x + y

# 実行
function1()
function2(10, 20)
function3(100, 200)
function4(50, 50)

r = function4(50, 50)

print('ex4 呼び出し', r)