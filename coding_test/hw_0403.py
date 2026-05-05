#hw_0403


str_ = ""                # 전역변수 문자열을 추가하기 위해 공백으로 둔다

# 재귀함수(recursion)재귀함수 내에서 자기자신을 호출하는 함
def factorial_(n, end):
    global str_          # 전역변수를 함수 안으로 호출한다
    # [탈출조건] n이 end값에 도달하면 문자열을 추가하고 더 이상 자신을 부르지 않고 멈춘다
    if n <= end:
        str_ += str(n)   
        return n         #마지막 값을 반환하여 재귀의 체인을 거슬러 올라간다
    # [재귀단계] 아직 end값에 도달하지 않았다면 문자열을 만들고 자신을 다시 호출
    else:
        str_ +=(str(n) + " * ")
        return n * factorial_(n - 1, end)

# while문 방식
# 조건이 참(True)인 동안 블록 내부를 계속 반복 실행하는 방식이다
# 재귀에 비해 메모리 사용량이 적고 직관적일 때가 많다
while True:
    
    #사용자에게 시작 값을 입력받음
    start = int(input("몇 펙토리알?(0입력시 종료):"))

    #[반복문 탈출 조건] 0을 입력하면 while 루프를 완전히 빠져나감
    if start == 0:
        print("안녕 잘가")
        break

    #사용자에게 중단 값을 입력받음
    stop = int(input("어디서 시멈출래?: "))
    #[예외 처리] 입력값이 정해진 범위를 지정 (0~10)
    if stop < 0:
        print("멈추는 값이 너무 작잖아! 다시 입력해!\n")
        continue
    #[예외 처리] 입력값이 정해진 범위를 지정 (0~10)
    elif stop > 10:
        print("멈추는 값이 너무 크잖아! 다시 입력해!\n")
        continue
    # 재귀함수를 호출한다
    result = factorial_(start, stop)
    # 최종 결과 출력 (식 + 결과값)
    print(start, " ! :"  + str_, " = ", result)

