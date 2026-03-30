'''
l=[1,2,3,1,2]
l1=[]
for i in l:
    if i not in l1 and l.count(i)>1 :
       l1.append(i)
print(l1)
'''
'''
l=["hi","python","is"]
l.sort(key=len)
print(l)
'''
'''
n=int(input('enter a number'))
a,b=0,1
for i in range(1,n+1):
    a,b=b,a+b
    print(a,end=' ')
'''
'''
n=int(input('enter a number'))
def prime(n):
    for i in range(2,n//2+1):
        if n%i==0:
            return 'not prime'
    return 'prime'
res=prime(n)
print(res)
'''
'''
s='hello world'
y=s.split()
l=[]
for i in y:
    l.append(i[::-1])
print(' '.join(l))

#olleh dlrow
'''
'''
s='{[()]}'
s1=[]
b=[]
def fun(n):
    for i in n:
        if i =='(' or i=='{' or i=='[':
            s1.append(i)
        else:
            if not s:
                return False
        if i ==')' and b!=')' and i=='}' and b!='}' and i ==']' and b!=']':
            return False
        if len(s1)==0:
            return True
res=fun(s)
print(res)

'''
'''
s='{[()]}'
s1=[]
s2=[]
for i in s:
    if i =='(' or i=='{' or i=='[':
        s1.append(i)
    else:
        s2.append(i)
if x in s:
    
'''
'''
s="{[()]}"
s1=''
s2=''
for i in s:
    if i =='(' or i=='{' or i=='[':
        s1=s1+i
    else:
        s2=i+s2
'''
'''
x=[4,1,7,3,9,2]
y=sorted(x[::2],reverse=True)
z=sorted(x[1::2])
a=[]
for i in range(len(y)):
    a.append(y[i])
    a.append(z[i])
print(a)
'''
'''
x=[3,4,5,6,7,13,7]
s=0
for i in range(len(x)):
    if i%2==0:
        for j in range(2,i//2+1):
            if x[i]%j==0:
                break
        else:
            s=s+x[i]
print(s)
'''
'''
1)  Write a python programming Anagram grouping using dictionary 
Input: ["eat", "tea", "tan", "ate", "nat", "bat"] 
output : { 
"aet": ["eat", "tea", "ate"], 
"ant": ["tan", "nat"], 
"abt": ["bat"] 
} 
'''
'''
x=["eat", "tea", "tan", "ate", "nat", "bat"]
l={}
for i in x:
    k=''.join(sorted(i))
    if k in l:
        l[k].append(i)
    else:
        l[k]=[i]
print(l)
'''
'''
2)  write a python programming count frequency of each word length 
input : ["hi", "hello", "cat", "dog", "python"] 
output : {2:1, 5:2, 3:2, 6:1} 
'''

x=["hi", "hello", "cat", "dog", "python"]
l={}
for i in x:
    r=len(i)
    if r in l:
        l[r]+=1
    else:
        l[r]=1
print(l)
