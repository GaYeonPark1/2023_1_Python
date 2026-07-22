#1. 변수 str에 위 결과 첫 문장인 문장열을 저장해 출력
#2. 변수 slen에 변수 str에 저장된 문자열의 길이를 저장해 출력
#3. 메소드 find()와 부분 문자열 슬라이싱 방법으로 중간 부분 문자열 '바람직하며 유일한' 출력
#4. 변수 str에 저장된 문자열에서 모든 공백을 제거해 출력

str='어떤 일에든 명확한 - 바람직하며 유일한 - 방법이 존재한다.'
print(str)
slen=len(str)
print(slen)
print('{}'.format(str [str.find('바람직하며 유일한'):str.find(' - 방'):1]))
print('{}'.format(str.replace(' ','')))

