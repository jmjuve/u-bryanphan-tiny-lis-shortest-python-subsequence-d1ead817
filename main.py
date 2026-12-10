from bisect import*
import os
p='/input/'
f=os.listdir(p)[0]
i=map(int,open(p+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(i)):
 d=[]
 for _ in range(next(i)):
  j=bisect_left(d,x:=next(i));d[j:j+1]=[x]
 print(len(d),file=w)
