#이벤트 처리의 함수를 다음과 같이 람다 함수로 연결
from tkinter import *

win=Tk()

str=['파이썬','코틀린']


def setstr(value):
    et.delete(0, END)
    et.insert(END, value)

et = Entry(win)
et.grid(row=0, column=0)


py=Button(win, text=str[0], command=lambda:setstr(str[0]))
ko=Button(win, text=str[1], command=lambda:setstr(str[1]))
py.grid(row=1, column=0)
ko.grid(row=1, column=1)


win.mainloop()


