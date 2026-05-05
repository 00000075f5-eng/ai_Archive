#팩토리알
def factorial(n):
    output = 1

    for i in range(n,0,-1):
        output *= i

    return output

print("5!:" ,factorial(5))

#재귀함수로 표현

def factorial_(n):
    if (n==1):
        return 1
    else:
        return n * factorial_(n-1)

print(factorial_(5))

#피보나치
def fibo(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo(n-1) + fibo(n-2)

print("피보나치 수 --> 0 1", end = ' ')
for i in range (2,20):
    print(fibo(i), end = ' ')


#하노이 탑
def hanoi_tower(n, fr,tmp,to):

    if (n == 1):
        print("원판1: %s --> %s" %(fr,to))
    else :
        hanoi_tower(n-1,fr,to,tmp)
        print("워판 %d: %s --> %s" % (n,fr,to))
        hanoi_tower(n-1,tmp,fr,to)

hanoi_tower(4, 'a','b','c')
#회문 나오면 포기하잫ㅎ
def palindrome(pStr):
    if len(pStr) <= 1:
        return True

    if pStr[0] != pStr[-1]:
        return False
    return palindrome(pStr[1:len(pStr)-1])

strAry = ["reaver","kayak","Borro wo rr ob","살금살금"]
for testStr in strAry:
    print(testStr,end = '-->')
    testStr = testStr.lower().replace('  ','')
    if palindrome(testStr):
        print('0')
    else:
        print('x')


#구구단
def gugu(dan, num):
    print("%d x %d = %d" %(dan,num,dan*num))
    if  num < 9:
        gugu(dan, num+1)
for dan in range(2,10):
    print("## %단 ##" % dan)
    gugu(dan,1)

#프랙탈 구하기#############던져 안햌
from tkinter import *

def drawCircle(x,y,r):
    global count
    count += 1
    canvas.create_oval(x-r,y-r,x+r,y+r)
    canvas.create_text=str(count),font=('',30)
    if r >=radius/2:
        drawCircle(x-r//2,y,r//2)
        drawCircle(x+r//2,y,r//2)

count = 0
wSize = 1000
radius = 400

window = Tk()
canvas = Canvas(window, height=wSize,wide=wSize,bg='white')

drawCircle(wSize//2,wSize//w,radius)

canvas.pack()
window.mainloop()
