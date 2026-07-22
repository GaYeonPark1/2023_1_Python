# 구문은 try except else finally 블록 모두 구현
# 1에서 4 사이의 입력이면 정상적으로 실행돼 입력한 대학 학년의 영어 이름이 출력
#1에서 4사이를 벗어나는 정수를 입력하면 블록try에서 raise로 예외 발생시켜 다음과 같이 출력

uyear={1:'freshman',2:'sophomore',3:'junior',4:'senior'}

try:
    year=int(input('대학교 몇 학년이지요'))
    if year>4 or year<1:
        raise Exception('1~4 정수를 입력하세요.')

except Exception as e:
    print('예외 발생 이름',type(e))
    print('예외 발생 이유',e)

else:
    print('{}학년:{}'.format(year, uyear[year]))
finally:
    print('예외 처리가 잘되는군요')



