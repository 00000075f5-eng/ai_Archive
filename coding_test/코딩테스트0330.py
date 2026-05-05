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

#########하노이 탑

def hanoi_tower(n, fr, tmp, to):
    if (n == 1):
        print("원판 1:%s --> %s" %(fr,to))
    else:
        hanoi_tower(n - 1, fr, to, tmp)
        print("원판 %d: %s --> %s"%(n,fr,to))
        hanoi_tower(n - 1, tmp, fr, to)
hanoi_tower(4,'A', 'B', 'C')

    
#########회문
def palindrome(pStr):
    if len(pStr) <= 1:
        return True

    if pStr[0] != pStr[-1]:
        return False

    return palindrome(pStr[1:len(pStr)-1])

strAry = ["reaver","kayak","Borrow or rab","주유소의 소유주","야 너 이번주 주번이 너야","살금살금"]

for testStr in strAry:
    print(testStr, end = '-->')
    testStr = testStr.lower().replace(' ','')
    if palindrome(testStr):
        print('0')
    else:
        print('X')
        
############프렉탈
from tkinter import*

def drawCircle(x,y,r):
    global count
    count += 1
    canvas.create_oval(x-r,y-r,x+r,y+r)
    canvas.create_text(x,y-r,text=str(count),font=('',30))
    if r >=radius/2:
        drawCircle(x-r//2, y, r//2)
        drawCircle(x+r//2, y, r//2)

count = 0
wSize = 1000
radius = 400
window = Tk()
canvas = Canvas(window, height=wSize,width=wSize,bg='white')

drawCircle(wSize//2,wSize//2, radius)

canvas.pack()
window.mainloop()

