#함수 zip()과 enumerate() 사용
fruits=['apple','banana','grapes','pear']
price=(1000,500,1200,1500)

fru=dict(zip(fruits, price))
print(fru)
print()

for i, fruits in enumerate(fru, start=1):
    print(str(i)+' '+str(fruits)+' 가격: '+str(fru[fruits]))
