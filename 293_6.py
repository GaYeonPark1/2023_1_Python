# 모듈 random의 sample()함수를 사용한 다음 문장으로 리스트 변수 lst에 저장
from random import sample

def filter():
    fil=[]
    for i in lst:
        if i%3==0:
            fil.append(i)
    return fil

lst=sorted(sample(range(1,31),6))

print('원 리스트:'+str(lst))
print('필터 리스트:'+str(filter()))
