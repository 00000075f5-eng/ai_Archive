str_ = ""

def factorial_(n, end):
    global str_
    if n <= end:
        str_ += str(n)
        return n
    else:
        str_ += (str(n) + " * ")
        return n * factorial_(n - 1, end)

while True:
        # 시작 값은 10으로 고정
    start = 10
    print(f"현재 설정된 팩토리얼: {start}")
        
    stop = int(input("어디서 멈출래?(0 입력시 종료): "))

    # 0 입력 시 종료
    if stop == 0:
        print("안녕 잘가")
        break

    # 예외 처리: 10보다 크거나 음수인 경우
    if stop < 0:
        print("멈추는 값이 너무 작잖아! 다시 입력해!\n")
        continue
    if stop > start:
        print("멈추는 값이 너무 크잖아! 다시 입력해!\n")
        continue

    str_ = ""
    result = factorial_(start, stop)
    print(f"{start} ! :{str_}  =  {result}\n")
