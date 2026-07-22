#1. 변수 distFromSun에 지구에서 태양까지의 거리인 149600000을 저장
#2. 변수 distFromMoon에 지구에서 달까지의 거리인 384400을 저장
#3. 지구에서 태양까지의 거리를 출력
#4. 지구에서 달까지의 거리를 출력
#5. 변수 ration에 distFromSum이 distFromMoon의 몇 배인지 계산
#6. 변수 ration를 정수로 출력
distFromSun=149600000;
distFromMoon=384400;

print('지구에서 태양까지의 거리 :'+str(distFromSun));
print('지구에서 달까지의 거리 :'+str(distFromMoon));

ration=distFromSun//distFromMoon;

print('태양은 지구의 '+str(ration)+'배');
