#Given a string, count how many words are in it.
#🔸 Input: "Python is super easy"
#🔸 Output: 4
'''
s='Python is supper easy'
y=s.split()
c=0
for i in y:
    c+=1
print(c)
'''
'''
s='Python is supper easy'
out=" "
c=1
for i in s:
    if i in out:
        c+=1
print(c)
'''
#⭐ Question 2: Find the Largest Odd Number in a List

#Given a list of numbers, return the largest odd number.
#If no odd numbers exist, return "No odd numbers".
#🔸 Input: [10, 23, 44, 19, 8]
#🔸 Output: 23
'''
def isodd(l):
    out=[]
    for i in l:
        if i%2!=0:
            out.append(i)
    print(max(out))
isodd([10,23,44,19,8])
'''
'''
x=[10,23,44,19,8]
y=[i for i in x if i%2!=0]
print(max(y))
'''
#Two strings are anagrams if they contain the same characters.
#🔸 Input: "listen", "silent"
#🔸 Output: Anagram
'''
def isanagram(s1,s2):
    if sorted(s1)==sorted(s2):
        return 'anagram'
    else:
        return 'not anagram'
res=isanagram('listen','silent')
print(res)
'''
'''
def isanagram(s1,s2):
    if (len(set(s1)^set(s2))==0):
        return 'anagram'
    else:
        return 'not anagram'

res=isanagram('silent','listen')
print(res)
'''
#Reverse only the vowels, but keep consonants in the same positions.
#🔸 Input: "hello"
#🔸 Output: "holle"
#(Only vowels positions change.)
'''
def isvowel(s):
    for i in s:
        if i in 'AEIOUaeiou':
            print(i)
isvowel('hello')
'''
'''
s='hello'
out=[]
for i in s:
    out.append(i)
if i in 'AEIOUaeiou':
    out[1],out[4]=out[4],out[1]
print(''.join(out))
'''
#⭐ Question 5: Print the Frequency of Each Character
#Print how many times each character appears, preserving order.
#🔸 Input: "banana"
#🔸 Output:
#b → 1  
#a → 3  
#n → 2
'''
def isfun(s):
    out={}
    for i in s:
        out[i]=s.count(i)
    return out
res=isfun('banana')
print(res)
'''
#Write a function that returns all numbers from 1 to n
#which are divisible by both 3 and 5 (i.e., divisible by 15).
#🔸 Input: 30
#🔸 Output: [15, 30]
'''
def isdivid(n):
    out=[]
    if n%3==0 and n%5==0:
        out.append(n)
        print(out)
    else:
       print('not divisible') 
isdivid(30)
isdivid(5)
isdivid(15)
'''
'''
def isdivid(n):
    out=[]
    for i in range(1,n+1):
        if i%3==0 and i%5==0:
            out.append(i)
    print(out)
isdivid(30)
'''
#⭐ Question 1: Count Digits, Letters, Spaces, Others
#Given a string, count
#digits
#alphabets
#spaces
#special characters
#🔸 Input: "Hello 123 @#"
#🔸 Output:
#Letters = 5  
#Digits = 3  
#Spaces = 2  
#Special = 2
'''
si='Hello 123 @#'
l=0
d=0
s=0
sp=0
for i in si:
    if i.isdigit():
        d+=1
    elif i.isspace():
        s+=1
    elif i.isalpha():
        l+=1
    else:
        sp+=1
print('digit=',d,'space=',s,'spectial=',sp,'letter=',l)
'''
#⭐ Question 2: Find Common Elements Between Two Lists
#Write a function that returns a list of items present in both lists.
#🔸 Input:
#[1, 2, 3, 4]
#[3, 4, 5, 6]
#🔸 Output:
#[3, 4]
#(Use loops, not sets.)
'''
l=[1,2,3,4]
l2=[3,4,5,6]
out=[]
for i in l:
    if i in l2:
        out.append(i)
print(out)
'''
#⭐ Bonus (Hard) – Find First Non-Repeating Character
#Given a string, find the first character that does not repeat.
#🔸 Input: “swiss”
#🔸 Output: w
'''
s='swiss'
for i in s:
    if s.count(i)<=1:
        print(i)
        break
'''
#palindrom checking:
'''
s="Race Car"
s1=s.replace(" ","")
s2=s1.lower()
if s2==s2[::-1]:
    print('palindrome')
else:
    print('not palindrome')
'''
#⭐ Question 4: Move All Zeros to the End
#Given a list, move all zeros to the end WITHOUT changing the order of other elements.
#🔸 Input: [0, 1, 0, 3, 12]
#🔸 Output: [1, 3, 12, 0, 0]
'''
l=[0,1,0,3,12]
zero=[]
non=[]
for i in l:
    if i==0:
        zero.append(i)
    else:
        non.append(i)
print(non+zero)
'''
'''
l=[0,1,0,3,12]
l.count(0)
l.remove(0)
l.remove(0)
print(l+[0,0])
'''
'''
#Given s = "var of var1 in the var2 of var3 in var4",
#write a program to replace all standalone occurrences of "var" with
#"variable" but keep words like "var1" or "var2" unchanged.
#Expected Output: "variable of var1 in the variable2 of var3 in variable4"
s='var of var1 in the var2 of var3 in var4'
y=s.split()
for i in y:
    if i=='var':
        i.replace('var','variable')
print(y)
'''
#27.Write a Python program to print all non-repeating elements in a list.
'''
l=[1,2,3,4,5,1,2,4]
l1=[]
for i in l:
   if l.count(i)==1:
        l1.append(i)
print(l1)
'''
#Given x = [1, 2, 3, 4, 5, 6] and sum = 6,
#write a program to find all pairs of numbers that add up to 6.
'''
x=[1,2,3,4,5,6]
target=6
for i in range(0,len(x)):
    for j in range(i+1,len(x)):
        if x[i]+x[j]==target:
            print([x[i],x[j]])
'''
#29. Write a Python program to calculate
#the factorial of a given number using a loop
'''
n=int(input('enter a number'))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)
'''
#31.  Write a Python program to extract and print
#unique characters from a given string.
#Input:aabbcdeff
#output:Unique characters: ['c', 'd', 'e']
'''
x='aabbcdeff'
out=[]
for i in x:
    if x.count(i)==1:
        out.append(i)
print(out)
'''









