# Chapter05_02_ex1
# Python使用者入力
# Input 使用方法
# 基本タイプ(str)

# ex1 - 例外処理
# try:
#     n = int(input("Enter a number : "))
#     print("OK, Your number is : ", n)
# except ValueError:
#     print("This is not a number")

# ex2 - 正しい答えを入力するまで持続
while True:
    try:
        n = int(input("Enter a number : "))
        print("OK, Your number is : ", n)
        break
    except ValueError:
        print("This is not a number")
    