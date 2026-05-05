def openbox():
    global count
    print("종이상자를 엽니다.")
    count -= 1
    if count ==0:
        print("**반지를 넣고 반환합니다.**")
        return
    openbox()
    print('종이상자를 닫습니다.')

count = 10
openbox()

#################3333
def addNumber(num):
    if num <= 1:
        return 1
    return num + addNumber(num-1)

print(addNumber(10))

#########펙토리얼
##########회문
##########하노이탑
##############프렉탈
#피보치 구구단 배열의 합
#3가지중 하나 추가로 실습

#########펙토리얼

str_ = ""
def factorial_(n):
    global str_
    if (n==1):
        str_ += str(1)
        return 1
    else:
        str_ += (str(n) + " * ")
        return n * factorial_(n-1)

result = factorial_(5)

print("5! :" + str_, " = ", result)
