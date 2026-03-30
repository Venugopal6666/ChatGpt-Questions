#1️⃣ Given a list, return the first non-repeating element.
#→ Example: [2,3,4,2,3,5] → 4
'''
l=[2,3,4,2,3,5]
for i in l:
    if l.count(i)==1:
        break
print(i)
'''
#2️⃣ Check if a list is monotonic (always increasing or decreasing).
'''
x=[-1,2,-1,4,5,6]
for i in range(len(x)):
    for j in range(i+1,len(x),2):
        if x[i]>x[j] or x[i]<x[j]:
            print('monotonic')
        else:
            print('non monotonic')
            
'''
#3️⃣ Move all negative numbers to the beginning, positives to the end.
'''
x=[1,2,-1,-3,4,5,-9]
l=[]
l1=[]
x=[l.append(i) if i>0 else l1.append(i) for i in x ]
print(l1+l)
'''
#8️⃣ Count pairs of elements whose sum is equal to K.
'''
l=[1,2,3,4,5,6]
k=8
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==k:
            print([l[i],l[j]])
'''
#2️⃣ Find the longest substring without repeating characters.
'''
s='banana'
m=''
for i in range(len(s)):
    for j in range(i+1,len(s)):
        sub=s[i:j]
    if sub == sub[::-1]:
        if len(sub)>len(m):
            m=sub
print(m)
'''
#3️⃣ Reverse the words in a sentence but keep characters same.
'''
"i love python"  "python love i"
s="i love python"
y=s.split()
l=[]
for i in y:
    l=[i]+l
print(' '.join(l))
'''
#7️⃣ Find the first repeated character in a string.
'''
s='banana'
for i in s:
    if s.count(i)>1:
        break
print(i)
'''
#1️⃣ Count frequency of words in a paragraph.
'''
s=''' '''In Python, a string is a sequence of characters, such as letters, numbers,
symbols, and spaces, used to represent textual data''' '''
y=s.split()
word={}
for i in y:
    word[i]=word.get(i,0)+1
print(word)
'''
#5️⃣ Recursive function to flatten nested lists.
'''
l=[1,[2,3],[4,[5]]]
x=[]
def isflat(y):
    for i in y:
        if type(i)==list:
           isflat(i)
        else:
           x.append(i)
    return x
res=isflat(l)
print(res)
'''
















