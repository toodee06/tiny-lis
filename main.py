from os import listdir;from bisect import*
f=listdir('/input')[0];a=[*map(int,open('/input/'+f).read().split())];o='';i=1
for _ in[0]*a[0]:
 t=[]
 for x in a[i+1:i+a[i]+1]:j=bisect_left(t,x);t[j:j+1]=[x]
 i+=a[i]+1;o+=str(len(t))+'\n'
open('/output/'+f[:-3]+'.out','w').write(o)
