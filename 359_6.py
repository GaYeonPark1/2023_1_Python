#모듈 numpy의 sin, cos함수 사용
#모듈 numpy의 linspace(from, to, step) 함수는 선형 구간을 지정한 구간의
#수만큼 분할한 값으로 구성된 배열(array)을 반환
#Matplotlib.pyplot의 plot() 함수의 키워드 인자 ls는 그래프 선 모양으로
#다음 네 가지 중 하나로 지정 가능: '-','--','-.',':'
#Matplotlib.pyplot의 grdi()는 바탕의 격자를 그림
#Matplotlib.pyplot의 grdi()는 범례를 그림
import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(-np.pi*2,np.pi*2,720)
cos,sin=np.cos(x), np.sin(x)

#plt.plot(x, sin, ls='.', label='sin')
#plt.plot(x, cos, ls='--', label='cos')

plt.title("Graph of sin cos")
plt.xlabel('radians')
plt.ylabel('value')
plt.grid()
plt.legend()
plt.show()


    
