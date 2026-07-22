3# 소수(prime number)인지를 판별한 2 이상의 정수 입력 >> 11
#정수 11는 소수이다.

num=int(input('소수(prime number)인지를 판별한 2 이상의 정수 입력 >> '))
prime=0
for n in range(2,num):
    if num%n==0:
        prime=0
        break;
    else:
        prime=1
           
                
if prime==0:
    print('정수 {}는 소수가 아니다'.format(num))    
else:
    print('정수 {}는 소수이다.'.format(num))


