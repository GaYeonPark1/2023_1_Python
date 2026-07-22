# with as 구문 사용
# 프로그램 출력 결
import pickle as pk

try:
    with open('worldcup.bin',mode='rb')as f:
        dmon=pk.load(f)
        pl=pk.load(f)

except FileNotFoundError as e:
    print(e)
    print('읽기 실패')

else:
    dmon[2018]='러시아'
    pl.add('프랑스')


print(dmon)
print(pl)

