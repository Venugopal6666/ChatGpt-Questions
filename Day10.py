'''
l=[9]
r=0
for i in l:
    r=r*10+i
res=r+1
s=[]
for i in str(res):
    s.append(int(i))
print(s)
'''
'''
l=[2,7,11,15]
t=9
for i in range(1,len(l)):
    if l[i-1]+l[i]==t:
        print([i-1,i])
'''
'''
l=[-1,0,1,2,-1,-4]
t=0
for i in range(len(l)):
    for j in range(i+1,len(l)):
        for k in range(j+1,len(l)):
            if l[i]+l[j]+l[k]==t:
                print([l[i],l[j],l[k]])
            break
'''
'''
n=int(input('enter a number'))
f=1
for i in range(1,n+1):
    f=f*i
    #print(i,'!','=',f)
    print(f'{i}! = {f}')
'''
'''
s='a10b20c0015x5'
s1=''
t=0
for i in s:
    if i.isdigit():
        s1+=i
    elif s1!='':
        t+=int(s1)
        s1=''
else:
    t+=int(s1)
print(t)
'''
'''
n=5
for a in range(1,n-1):
    print(a<<n)
    break
'''
'''
l=[-1,0,1,2,-1,-4]
for i in range(len(l)):
    for j in range(i+1,len(l)):
        for k in range(j+1,len(l)):
            if l[i]+l[j]+l[k]==0:
                print([l[i],l[j],l[k]])
            break
'''        
