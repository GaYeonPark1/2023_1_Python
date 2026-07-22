#1 while True: 반복문을 사용
#2 반복 내부에서 표준 입력을 받아 replay변수에 저장
#3 입력된 문자열을 출력
#4 변수 replay가 quit or stop이면 반복을 종료
#5 마지막으로 종류를 문자열 center(20,'*')메소드로 호출

while True:
    reply=input('종료하려면 "stop" 또는 "quit" 입력?  ')
    print(reply)
    if(reply=='quit'):
        break;
    elif(reply=='stop'):
        break;
print(' 종료 '.center(20, '*'))
