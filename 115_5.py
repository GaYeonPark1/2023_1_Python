#입력 문자열 13:40:15, '13시 40분 15초'로 출력
#hours, mins, secs=time.split('.')활용
time=input("시각 정보(16:30:15) 입력>> ")
print('입력 시각 정보:',str(time))
hours, mins, secs=time.split(':')
print('{}시 {}분 {}초'.format(hours, mins, secs))

