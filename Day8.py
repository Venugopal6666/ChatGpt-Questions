#🟦 1. Reverse a string without using slicing or reversed()
#Input: "python"
#Output: "nohtyp"
'''
s='python'
r=''
for i in s:
    r=i+r
print(r)
'''
#🟩 2. Check if a string is a palindrome
#Example: "madam" → True
'''
s='madam'
if s == s[::-1]:
    print('True')
else:
    print('false')
    
'''
#🟧 3. Count frequency of each character in a string
#Example: "banana"
#Output: {b:1, a:3, n:2}
'''
s='banana'
out={}
for i in s:
    out[i]=out.get(i,0)+1
print(out)
'''
#🟥 4. Find the first non-repeating character
#Example: "teeter" → 'r'
'''
s='teeter'
for i in s:
    if s.count(i)==1:
        print(i)
        break
'''
#🟨 5. Check if two strings are anagrams
#Example: "listen" & "silent"
'''
s1='listen'
s2='silent'
if len(set(s1)^set(s2))==0:
    print('anagram')
else:
    print('not anagram')
    
s1='listen'
s2='silent'
if sorted(s1)==sorted(s2):
    print('anagram')
else:
    print('not anagram')
'''
#🟪 6. Find missing number from list 1 to N
#Input: [1,2,4,5]
#Missing = 3
'''
x=[1,2,4,5]
n=5
s=sum(x)
a=n*(n+1)//2
r=a-s
print(r)
'''
#🟫 7. Move all zeros to the end of the list
#Input: [1,0,2,0,5]
#Output: [1,2,5,0,0]
'''
x=[1,0,2,0,5]
z=[i for i in x if i==0]
y=[i for i in x if i>0]
y.extend(z)
print(y)
#print(y+z)
#which one is best
'''
#🔶 9. Remove duplicates from a list (preserving order)
'''
x=[1,1,2,2,3,3,4,5,7]
#print(list(set(x)))
l=[]
for i in x:
    if i not in l:
        l.append(i)
print(l)
'''
#🔵 10. Print Fibonacci series up to N terms
'''
n=int(input('enter a number'))
a,b=0,1
for i in range(1,n+1):
    a,b=b,a+b
    print(a,end=' ')
'''
#🔴 11. Check if a number is prime
'''
n=int(input('enter a number'))
for i in range(2,n//2+1):
    if n%i==0:
        break
else:
    print('prime number')
'''
'''
n=int(input('enter a number'))
c=0
for i in range(1,n+1):
    if n%i==0:
        c+=1
if c==2:
    print('prime')
else:
    print('not prime')
'''

#🟠 12. Find sum of all digits of a number
#Example: 123 → 6
'''
n=int(input('enter a number'))
s=0
while n>0:
    r=n%10
    s=s+r
    n=n//10
print(s)
'''
#🟣 13. Find largest word in a sentence
#Example: "I love programming" → programming
'''
s='I love programming'
m=''
y=s.split()
for i in y:
    if len(i)>len(m):
        m=i
print(m)
'''
#⚫ 15. Merge two sorted lists into one sorted list (without using sort())
'''
s1=[1,2,3,4]
s2=[5,6,1,2]
s1=s1+s2
for i in range(len(s1)):
    for j in range(i+1,len(s1)):
        if s1[i]>s1[j]:
            s1[i],s1[j]=s1[j],s1[i]
print(s1)
'''
#🟤 14. Find maximum occurring character in a string
#Example: "mississippi" → 'i'
'''
s='mississippi'
out={}
for i in s:
    out[i]=out.get(i,0)+1
print(max(out,key=out.get))
'''
'''
n=[1,2,3]
for i in n:
    print(i)
    n.remove(i)
'''
'''
i=5
print([i for i in range(3)])
print(i)
'''
'''
print(bool('False'))
print(bool(''))
'''
'''
x=[1,2,3]
print(x*2)
print([x]*2)
'''
'''
x=[1,2,3]
y=x
y=y.append([4,5])
print(x)
print(y)
'''
'''
def rec(n):
    if n<=1:
        return 1
    return n*rec(n-2)
print(rec(5))
'''
'''
n=5
for i in range(n,0,-1):
    print(' '.join(str(x) for x in range(1,i+1)))
'''
