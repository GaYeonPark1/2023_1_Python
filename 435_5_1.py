import pickle as pk

wc={2010:'남아프리카공화국',2014:'브라질'}
win={'스페인','독일'}

with open('worldcup.bin',mode='wb')as f:
    pk.dump(wc,f)
    pk.dump(win,f)

print('바이너리 파일 쓰기 완료!'.center(30,'*'))
