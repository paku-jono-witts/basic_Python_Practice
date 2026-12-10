import random
num = random.randint(1, 100)
count = 0
replay = ""
maxCount = 0

while True:
    try:
        maxCount = int(input("정답 맞출 수 있는 기회를 설정하세요 : "))
        if maxCount > 0:
            break
    except ValueError:
        print("정수형 숫자만 입력하세요.")
        print()
        continue

while count <= maxCount:
    
    if maxCount > count:
        print('======숫자 맞추기 게임======')
        try:
            guess = int(input('1~100 사이의 숫자를 입력하세요: '))

        except ValueError:
            print("정수형 숫자만 입력하세요")
            continue
        
        if guess > 100 or guess < 1:
            print("범위 안에 숫자를 입력해 주세요")
            print()
            continue

        count += 1

        if guess > num:
            print("더 작은 숫자입니다!")
        elif guess < num:
            print("더 큰 숫자입니다!")
        elif guess == num:
            print("정답입니다 !")
            break
    
    else:
        print()
        print("기회를 전부 사용하셨습니다.")
        print(f"정답은 {num} 입니다.")
        break

print()
print(f"총 시도 횟수 : {count}")