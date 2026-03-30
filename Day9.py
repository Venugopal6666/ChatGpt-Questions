'''
n=int(input('enter a number'))
a,b=0,1
for i in range(1,n+1):
    print(a,end=' ')
    a,b=b,a+b
'''
'''
l=[10,20,30,40,50]
m=float('-inf')
for i in l:
    if i>m:
        m=i
print(m)
'''
'''
s='programming'
for i in s:
    if s.count(i)==2:
        print(i)
'''
'''
l=[1,-2,3,-4,5]
x=[i for i in l if i<0]
y=[i for i in l if i>0]    
print('Positives',y,'Negitives',x)
'''
'''
s='python'
c=0
for i in s:

    c+=1
print(c)
'''
'''
def fact(n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)
res=fact(5)
print(res)
'''
'''
l=[2,3,3,3,1,2,2]
c=float('-inf')
for i in l:
    if l.count(i)>c:
        c=i
print(c)
'''
'''
l=[1,2,2,3,3,3]
out={}
for i in l:
    out[i]=out.get(i,0)+1
print(out)
'''
'''
l=[1, [2, 3], [4, [5]]]
out=[]
def flat(n):
    for i in n:
        if type(i)==list:
            flat(i)
        else:
            out.append(i)
    return out
res=flat(l)
print(res)

'''
'''
s1="silent"
s2="listen"
if sorted(s1)==sorted(s2):
    print('anagram')
else:
    print('not anagram')
'''
'''
l1=[1,2,3]
l2=[3,4,5]
l1.extend(l2)
print(list(set(l1)))
'''
'''
n=29
for i in range(2,n//2+1):
    if n%i==0:
        break
else:
    print('prime')
'''
'''
l=[1,2,2,3,4,4,5]
print(list(set(l)))
'''
'''
s="hello world"
c=0
for i in s:
    if i in 'AEIOUaeiou':
        c=c+1
print(c)
'''
'''
s="Python is super powerful"
max=''
y=s.split()
for i in y:
    if len(i)>len(max):
        max=i
print(max)
'''
'''
l=[1,2,3,4,5,6]
t=7
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==t:
            print((l[i],l[j]),end=' ')
'''
'''
s="programming"
r=""
for i in s:
    if s.count(i)<=2:
        r=r+i
print(r)
'''
'''
l=[1,2,4,5]
n=5
at=n*(n+1)//2
r=sum(l)
out=at-r
print(out)
'''
'''
l=[1, [2, [3, [4]], 5]]
out=[]
def flat(n):
    for i in n:
        if type(i)==list:
            flat(i)
        else:
            out.append(i)
    return out
res=flat(l)
print(res)
'''
'''
s='babad'
m=''
for i in range(len(s)):
    for j in range(i+1,len(s)):
        sub=s[i:j]
        if sub in s[::-1]:
            if len(sub)>len(m):
                m=sub
print(m)
'''
'''
s='banana'
out={}
for i in s:
    out[i]=out.get(i,0)+1
    res=sorted(out.items())
print(dict(res))
'''
'''
n=int(input('enter a number'))
def fun(s):
    for i in range(1,n+1):
        if i%2==0:
            yield i
for i in fun(n):
    print(i,end=' ')
    
'''
###########
'''
s='python'
r=''
for i in s:
    r=i+r
print(r)
'''
'''
s='programming'
out={}
for i in s:
    out[i]=out.get(i,0)+1
print(out)
'''
'''
l=[10,20,30,40]
l1=sorted(l)
print(l1[-2])
'''
'''
l=[10,20,30,40]
f=float('-inf')
s=float('-inf')
for i in l:
    if i>f:
        s=f
        f=i
    if s>i and i<f:
        s=i
print(s)
'''
'''
l=[1,[2,[3,[4]],5]]
out=[]
def flat(n):
    for i in n:
        if type(i)==list:
            flat(i)
        else:
            out.append(i)
    return out
res=flat(l)
print(res)
'''
'''
n=int(input('enter a number'))
a,b=0,1
for i in range(1,n+1):
    print(a,end=' ')
    a,b=b,a+b
'''
'''
s='babad'
r=''
for i in range(len(s)):
    for j in range(i+1,len(s)):
        sub=s[i:j]
        if sub in s[::-1]:
            if len(sub)>len(r):
                r=sub
print(r)
'''
'''
s='i love python'
r=[]
y=s.split()
for i in y:
    r=[i]+r
print(' '.join(r))
'''
'''
n=int(input('enter a number'))
def fun(n):
    for i in range(1,n+1):
        if i%2==0:
            yield i
for i in fun(n):
    print(i,end=' ')
'''
'''
s1='silent'
s2='lisent'
if sorted(s1)==sorted(s2):
    print('anagram')
else:
    print('not')
'''
'''
n=int(input('enter a number'))
for i in range(2,n//2+1):
    if n%i==0:
        print('not prime')
        break
else:
    print('prime')
'''
#reverse of a number
'''
n=int(input('enter a number'))
r=0
while n>0:
    s=n%10
    r=r*10+s
    n=n//10
print(r)
'''
'''
n=int(input('enter a number'))
for i in range(1,11):
    print(n,'*',i,'=',n*i)
'''
'''
n=int(input('enter a number'))
s=0
for i in range(1,n//2+1):
    if n%i==0:
        s+=i
if s==n:
    print('perfect')
else:
    print('not perfect')
'''
'''
n=int(input('enter a number'))
d=len(str(n))
s=0
bkp=n
while n!=0:
    r=n%10
    s=s+r**d
    n=n//10
if s==bkp:
    print('arm')
else:
    print('not')
'''
'''
n=int(input('enter a number'))
s=0
bkp=n
while n!=0:
    t=n%10
    f=1
    while t>1:
        f=f*t
        t=t-1
    n=n//10
    s=s+f
if s==bkp:
    print('strong')
else:
    print('not strong')
'''
'''
l=[i**2 if i%2==0 else i**3 for i in range(1,21) ]
print(l)
'''
#binary search
'''
x=[1,2,3,7,4,9,8,5,6]
x.sort()
def binary(x,y):
    s=0
    e=len(x)-1
    while s<=e:
        m=(s+e)//2
        if x[m]==y:
            return m
        elif y<x[m]:
            e=m-1
        else:
            s=m+1
    return -1
res=binary(x,6)
print(res)
'''
'''
s='abc'
for i in range(len(s)):
    for j in range(1,len(s)+1):
        print(s[i:j])
'''
l=[0,0,1,1,1,2,2,3,3,4]
k = 1
for i in range(1,len(l)):
    if l[i]!=l[i-1]:
        l[k]= l[i]
        k+=1
print(k)
