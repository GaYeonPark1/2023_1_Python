try:
    m=int(input('월(month)입력>'))
    if not(1<=m<=12):
        raise Exception('1-12사이의 정수를 입력하세요.')
        
except Exception as e:
    print('예외 발생 이유: {}'.format(e))
else:
    print('%d월: 잘 입력했습니다.'%m)



