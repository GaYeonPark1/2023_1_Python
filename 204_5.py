# 리스트 sports에 insert() 메소드로 직접 팀원 수를 삽입
# 리스트 sports의 홀수 참조에 빈 문자 ''을 insert 메소드로 삽입
# 위 결과 리스트에서 슬라이스 sports[1::2]에 num을 대입

sports=['축구','야구','농구','배구']
num=[11,9,5,6]

for i in range(len(sports)):
    sports.insert((i*2+1),num[i])
print('메소드 insert()로 팀원 수 삽입')
print(sports)

sports=['축구','야구','농구','배구']
for i in range(len(sports)):
    sports.insert((i*2+1),'')
print('메소드 insert()로 '' 삽입')
print(sports)

print('슬라이스 sports[1::2]에 num을 대입')
sports[1::2]=num
print(sports)
        
