#⭐ Q9: Check if list is palindrome3
#Input:[1,2,3,2,1]
#Output:Palindrome
'''
x=[1,2,3,2,1]
out=[]
for i in x:
    out.append(i)
if x==out:
    print('palindrome')
else:
    print('not palindrome')
'''
'''
x=[1,2,3,2,1]
y=x[::-1]
if x==y:
    print('palindrome')
else:
    print('not palindrome')
'''
#⭐ Q8: Find pair of numbers whose sum equals target
#Input:[2,4,6,8,10] , target = 12
#Output:(2,10)(4,8)
'''
x=[2,4,6,8,10]
target=12
for i in range(len(x)):
    for j in range(i+1,len(x)):
        if x[i]+x[j]==target:
            print([x[i],x[j]])
'''
#⭐ Q6: Merge two sorted lists into one sorted list (without using sort())
#Input:[1,3,5,7][2,4,6,8]
#Output:[1,2,3,4,5,6,7,8]
'''
x=[1,3,5,7]
y=[2,4,6,8]
z=[]
for i in x:
    if i%2!=0:
        z.append(i)
print(sorted(z+y))
'''
'''
x=[1,3,5,7]
y=[2,4,6,8]
for i in x:
    if i%2!=0:
        y.append(i)
for j in range(len(y)):
    for k in range(j+1,len(y)):
        if y[j]>y[k]:
            y[j],y[k]=y[k],y[j]
print(y)
'''
#⭐ Q5: Print the second most frequent character
#Input:"mississippi"
#Output:s
'''
s='mississippi'
out={}
for i in s:
    out[i]=s.count(i)
y=out.keys()
print(max(y))
'''
#⭐ Q3: Remove duplicates but keep order
#Input:[10,20,20,10,30,40,30]
#Output:[10,20,30,40]
'''
x=[10,20,20,10,30,40,30]
out=[]
for i in x:
    if i not in out:
        out.append(i)
print(out)
'''
#⭐ Q1: Count how many letters, digits, and special characters
#Input: "Hello123@#"
#Output example:Letters = 5  Digits = 3  Special = 2
'''
si='Hello123@#'
l=0
d=0
s=0
for i in si:
    if i.isalpha():
        l+=1
    elif i.isdigit():
        d+=1
    elif i in '!@#$%^&*{}[]':
        s+=1
print('Letter:',l,'Digit:',d,'Spectial:',s)
'''
#⭐ Q4: Check if two strings are rotation of each other
#Input:s1 = "abcde",s2 = "cdeab"
#Output:Rotation
'''
s='abcde'
s1='cdeab'
if s[2:]+s[:2]==s1:
    print('rotation')
else:
    print('not rotation')
'''
s='abcde'
s1='cdeab'
s1=s+s
print(s1)
#⭐ Q2: Find the longest word in a sentence
#Input:"Python is very powerful language"
#Output:powerful
'''
s='Python is very powerful language'
out={}
l=0
y=s.split()
for i in y:
    out[i]=s.count(i)
res=list(out.keys())
for j in range(len(res)):
    for k in range(j+1,len(res)):
        if j>k :
            res[j],res[k]=res[k],res[j]
print('large string is:',res[-2])
'''
#⭐ Q7: Reverse each word in a sentence, but keep order same
#Input:"I love python"
#Output:"I evol nohtyp"
'''
s='I love python'
r=''
z=''
for i in s:
    r=i+r
y=r.split()
for i in y:
    z=i+' '+z
print(''.join(z))
'''
#⭐ Q10 (Hard): Print pattern
'''For n = 5
*
* *
* * *
* * * *
* * * * *'''

















