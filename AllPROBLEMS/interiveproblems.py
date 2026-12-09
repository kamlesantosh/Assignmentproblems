#largest or second or min sec min (1)
#for while debugging (1)
#list tuple sets dict string  (1)
#prime arm fibanci fact (1)
#sorting  and searching (1)
# anagrams
#reverse a number 
#move zeros to end
#missing number

#1) givem list find largest number
# a=[1,2,3,4,5,6,7,8] #output:-8
# larg = a[0]
# for i in a:
#     if i>larg:
#         larg=i
# print(larg)
# =====================
# find given list second largest number
# a=[1,2,3,4,5,6,7,8] #output:- 7,8
# larg = a[0]
# second_larg = a[0]
# for i in a:
#     if i>larg:
#         second_larg=larg
#         larg=i
#     elif second_larg>larg:
#         second_larg=i
# print(second_larg)
# =============================
#find given list find third largst number 
# a=[1,2,3,4,5,6,7,8] #output:- 6,7,8
# larg=a[0]
# sec_larg=a[0]
# thrid_larg=a[0]
# for i in a:
#     if i>larg:
#         thrid_larg=sec_larg
#         sec_larg=larg
#         larg=i
#     elif sec_larg>larg:
#         sec_larg=thrid_larg
#         sec_larg=i
#     elif thrid_larg>sec_larg  :
#         thrid_larg=i
# print(thrid_larg,sec_larg,larg)
# ==========================================
# 2) given list find smallest number 
# a = [1,2,3,4,5,6,7,8] #output:-1,2,3
# small = 10000
# sec_small = 10000
# thrid_small = 10000
# for i in a:
#     if i < small:
#         thrid_small = sec_small
#         sec_small = small
#         small = i
#     elif i < sec_small:
#         thrid_small = sec_small
#         sec_small = i
#     elif i < thrid_small:
#         thrid_small = i
# print(small, sec_small, thrid_small)
# ================================
# 3)sorting  #[0,1,2,3,4,5]
# a=[0,2,1,3,4,5]
# n=len(a)
# is_swap=True
# while(is_swap):
#     is_swap=False
#     for i in range(n-1):
#         if(a[i]>a[i+1]):
#             is_swap=True
#             a[i],a[i+1]=a[i+1],a[i]
# print(a)

# a=[0,2,1,3,4,5]
# for i in range(len(a)-1):
#     for j in range(len(a)-1):
#         if a[j] >a[j+1]:
#             a[j],a[j+1]=a[j+1],a[j]
# print(a)
# =======================================
# 4)sorching
# a = [1,2,3,4,5,6,7,8,9,10]
# l=0
# r=len(a)
# target = 6
# while r >= l:
#     mid = (l+r)//2
#     if (a[mid] == target):
#         print("found",mid)
#         break
#     elif a[mid] > target:
#         r = mid-1
#     elif a[mid] < target:
#         l=mid+1

# a = [1,2,3,4,5,6,7,8,9,10]
# tagrt = 3
# for i in a:
#     if a[i]==tagrt:
#         print("it is found",i)
#         break
#=================================
# 5)prime number
# n=int(input("enter a prime number: "))
# count = 0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
# if count == 2:
#     print("it is a prime")
# else:
#     print("it is not a prime")

# n=int(input("enter the number : "))
# if n>1:
#     is_prime = True
#     for i in range(2,n):
#         if n%i==0:
#             is_prime=False
#         break
#     if is_prime:
#         print("it is an prime")
#     else:
#         print("it is not a prime")
# else:
#     print("not a prime")
# =====================================
# 6) armstrong
# n=int(input("enter the number: "))
# temp =n
# total = 0
# while temp > 0:
#     digit = temp%10
#     total=total+digit**3
#     temp=temp//10
# if n == total:
#     print("it is an amstrong number")
# else:
#     print("it is not an amstrong number")
# ==========================================
# 7) fabnacci number #0utput:- 0 1 1 2 3 5 8 
# n = int(input("enter the number: "))
# a=0
# b=1
# for i in range(n):
#     print(a, end=" ")
#     c=a+b
#     a=b
#     b=c
# ============================================
#8) factorial
# a=int(input("enter the number: "))
# fact=1
# for i in range(1,a+1):
#     fact*=i
# print(fact)
# ===============================================
# 9)anagrams
# s="list"
# s1="tsil"
# if sorted(s)==sorted(s1):
#     print("it is an anagram")
# else:
#     print("it is not anagram")

# s="list"
# s1="tsil"
# if len(s)==len(s1):
#     for i in s:
#         count=0
#         for j in s1:
#             if i==j:
#                 count+=1
#         if count==0:
#             print("it is  not an anagram")
#     else:
#         print("it is  anagram")
# else:
#     print("it is not find")
# =====================================
#10)reverse a number 
# n=int(input("enter the number: "))
# rev=0
# while n >0:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)
#========================================
# 11) give number palidrom or not 
# n=int(input("enter the number: "))
# rev = 0
# temp=n
# while n >0 :
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# if temp==rev:
#     print("it is an palindrom")
# else:
#     print("it is an not aplidrom")
#============================================
# 12) revers a string
# s = input("enter the string : ")
# rev =""
# for i in s:
#     rev = i+rev
# print(rev)
# ======================================================
# 13) given string in palindrom or not with out using built functions
# s = input("enter the string : ")
# rev=""
# for i in s:
#     rev=i+rev
# if s==rev:
#     print("it is an palindrom")
# else:
#     print("it is not an palindrom")
#=============================================
#14) move zeros to end give an list move zeros last #ouput:- [1, 2, 4, 5, 6, 0, 0, 0, 0]
# a = list(map(int, input("Enter numbers: ").split()))
# zero=[]
# non_zero=[]
# for i in a:
#     if i==0:
#         zero.append(i)
#     else:
#         non_zero.append(i)
# print(non_zero+zero)
# =============================================
#15) given list missing number missing number
# a=[1,2,3,5,6,7,8]
# for i in range(1,len(a)):
#     if i not in a:
#         print("missing number:",i)
# a=[1,2,3,4,6,7,8]
# for i in range(1,len(a)):
#     count=0
#     for j in a:
#         if i==j:
#             count+=1
#     if count==0:
#         print("missing number: ", i)

#=======================================================
# 16) given string count vowels
# a =input("enter the string: ")
# count=0
# for i in a:
#     if i in 'aeiou':
#         count+=1
# print(count)
#=======================================================
# 17) given string print duplicat values
# name="aabbcde"
# for i in name:
#     if name.count(i)>1:
#         print(i)
# ==============================================================
# 18) frequence #{1: 1, 2: 2, 3: 1, 4: 1, 5: 2}
# a =list(map(int,input("enter the list : ").split()))
# d={}
# for i in a:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)
# ================================================================
# 19) given arr total sum #output:- 15
# a =list(map(int,input("enter the list : ").split()))
# total = 0
# for i in a:
#     total+=i
# print(total)
#====================================================================
#20) given arr remove duplicates
# a =list(map(int,input("enter the list : ").split()))
# res = []
# for i in a:
#     if i not in res:
#         res.append(i)
# print(res) 
# =================================================================
#21) perfecct number ot not 
# n=int(input("enter the number: "))
# sum = 0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# if sum==n:
#     print("it is an perfect number")
# else:
#     print("it is not an perfect number ")
#===================================================================
#22) given list count vowels and consonants
# n=input("enter the string: ")
# vowels_count=0
# consonants_count = 0
# for i in n:
#     if i in 'aeiou':
#         vowels_count+=1
#     else:
#         consonants_count+=1
# print('vowels =', vowels_count,'consonants = ',consonants_count)
#=====================================================================
# 23)arr = [1,2,3,7,5]
# target = 10
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]+arr[j] == target:
#             print(arr[i],arr[j])
#==================================================
# 24)from collections import Counter
# a=[1,2,3,4,5,1,2,4,5]
# for key , val in Counter(a).items():
#     if(val==1):
#         print(f"uniquee val {key}")
#     else:
#         print(f"duplicates {key}")

# k=Counter([1,2,3,4,5,1,2,4,5])
# print(k.most_common(1))
# =============================================
#25) input = [1, 2, -3, -1, 4, -5]
# pos = []
# neg = []
# for i in input:
#    if i >= 0:
#       pos.append(i)
#    else:
#        neg.append(i)
# print(pos,neg)
# res=[]
# for i in range(len(pos)):
#    res.append(pos[i])
#    res.append(neg[i])
# print(res)
# =============================================
# 26)
# n = 29
# count = 0
# while n > 0:
#   rem =  n%2
#   if rem == 1:
#     count+=1
#   n=n//2
# print(count)
# ============================================
# 27)
# n = [2, 2, 1, 1, 1, 2, 2]
# d={}
# for i in n:
#     if i not in d:
#         d[i]=1
#     else:
#         d[i]+=1
# print(d)
# res = 0
# for key,val in d.items():
#     if val>len(n)//2:
# ==============================================
#28)
# arr = [11,2,3,8,19] # in give an array find peak leman
# for i in range(len(n)):
#     if i==0:
#         if n[i] > n[i+1]:
#             print(n[i],i)
#     elif i==len(n)-1:
#         if n[i] > n[i-1]:
#             print(n[i],i)
#     else:
#         if n[i]  > n[i-1] and n[i] > n[i+1]:
#             print(n[i],i)

# ================================================
#29)
# arr  = [1,2,3,4,5,6,7,8,9]
# k=3
# size = len(arr)//k
# for i in range(0,len(arr),size):
#     group = []
#     for j in range(i+size-1, i-1, -1):
#         if j<len(arr):
#             group.append(arr[j])
#     print(group)
# ======================================
# 30)
# arr1 = [1, 2, 3] 
# arr2 = [2, 3, 4]
# result = []
# for i in arr1:
#   if i not in result:
#     result.append(i)
# for i in arr2:
#   if i not in result:
#     result.append(i)
# print(result)
# ================================
# 31)
# a = [4, 8, 15, 16, 23, 42]
# total=0
# count=0
# for i in a:
#   total+=i
#   count+=1
# avg = total/count
# print(avg)
# ==========================================