# # 1.Remove duplicates characters while maintaining order
# s ="hello good morning"
# s1 =""
# for i in s:
#     if i not in s1:
#         s1+=i
#         print(s1)
# cou =0
# for i in s :
#     if i =='o':
#         cou+=1
# print(cou)
#
# from collections import Counter
# print(Counter(s))
#
# out_put ={}
# for i in s:
#     out_put[i]=out_put.get(i,0)+1
# print(out_put)
#
# s2 =s.replace(" ","")
# print(s2)
#
# pal ="Never odd or even"
#
# pal.lower()
# pal.replace(" ","")
# if pal == pal[::-1]:
#     print(pal[::-1])
# else:
#     print("not")
#
#
#
# lis =[10,20,30]
# lis2 =[1,3]
# lis1=0
# print(list(zip(lis2,lis)))
######################################################################################
# bubble Sort
from operator import index

# lis =[10,20,55,12,5,3,2,1]
# for i in range(0,len(lis)-1):
#     for j in range(0,len(lis)-1):
#         if lis[j]>lis[j+1]:
#             lis[j],lis[j+1]=lis[j+1],lis[j]
# print(lis)
#######################################################################################
# numbers =[25,1,45,3,4789]
# for num in numbers:
#   if num==0 and num==1:
#       print("Not a prime")
#   elif num>1:
#       for i in range(2,num):
#           if i%1==0:
#               print("Not a prime")
#           else:
#               print("Prime")

####################################################################################
# prime number
# num =[10,5,6,9,7,11,17]
# for i in num:
#     for j in range(2,i):
#         if i%j ==0:
#             break
#     else:
#         print("prime",i)
#     if prime:
#         print(f"{i} Prime")
#     else:
#         print(f"{i} not Prime")
# pri =Prime_num(8)
# print(pri)
####################################################################################
#reverse the string and replace the space with the same index

# s ="My Name Is Venkatesh"
# s1 =s[::-1].replace(" ","")
# output =""
# index =0
# for char in s:
#     if char==" ":
#         output+=" "
#     else:
#         output +=s1[index]
#         index+=1
# print(output)

############################################################################
#without comprehence
# s ="hai how are you"
# s1=s[::-1].split()
# s2 =s1[::-1]
# output =" ".join(s2)
# print(output)
# # using list comprehance
# s ="hai how are you"
# output =" ".join([word[::-1]for word in s.split()])
# print(output)

####################################################################################################
# group the list of tuples in sqeuencial order
# lis=[101,102,103,110,111,112,201,202,203,204]
# # # output =[(101,102,103),(110,111,112),(201,202,203,204)]
# lis1 =[]
# output=[]
# for i in range(1,len(lis)):
#     if lis[i]==lis[i-1]+1:
#         lis1.append(lis[i])
#     else:
#         output.append(tuple(lis1))
#         lis1 =[lis[i]]
# output.append(tuple(lis1))
# print(output)

#############################################################################################
# s ="helllo"
# s1 ={}
# for i in s:
#     if s.count(i)>2:
#         s1[i]=s.count(i)
#     if i not in s1:
#         s1[i] =1
#     else:s1[i] +=1
# print(s1)

################################################################################################

# def tail(lis):
#         res =lis[-2:]
#         return res
# l =[10,1,5,6]
# print(tail(l))

###############################################################################################
#69  write function named is_perfect_square that accepts a number and returns True
# if it's a perfect square and False if its not.

# def per_square(num):
#     if type(num) == int:
#         return num**2
#     else:
#         return "its not a perfect Square"
#
# print(per_square(5.3))

#########################################################################################
#0 Write a program to get all the duplicate items and the number of times the item is repeated in the list. *
# names =["apple", "google", 'apple', 'yahoo', 'yahoo', "facebook" , "apple", 'gmail', 'gmail', 'gmail', 'gmail']
# d ={}
# def rep(name):
#     for i in name:
#         if name.count(i)>1:
#            d[i] = name.count(i)
#     return d
# print(rep(names))

########################################################################################################
# write a program to count the number of occurrences of each word in a file.**
# d={}
# with open (r"D:\text.txt","w") as f:
#     f1=f.writelines(["hello ","hai ","bxb ","how are you\n","hello ","hai ","how are you\n","hello ","hai ","how are you\n"])
# with open(r"D:\text.txt","r") as f:
#     f2 =f.read()
#     for i in f2.split():
#         d[i]=f2.count(i)
# print(d)

# Write a program to count the number of occurrences of vowels in a file. **
# d ={}
# with open(r"D:\text.txt","r") as f:
#     f2 =f.read()
#     for i in f2:
#         if i in "AEIOUaeiou":
#             d[i]=f2.count(i)
# print(d)
# #####################################################################################
# lis=[10,13,12,20,30,21,22,11]
# #o/p =[[10,11,12,13],[20,21,22],[30]]
# lis.sort()
# d={}
# for i in lis:
#     res= i//10
#     if res not in d:
#         d[res]=[]
#     d[res].append(i)
#     result =d.values()
# print(list(result))
####################################################################################################

#3 write a program to print all nuneric values in a list*
# items =['apple', 1.2, 'google','12.6', 26, '100' ]
# lis =[]
# for i in items :
#     if type(i) == int or type(i)== float:
#         lis.append(i)
# print(lis)

#############################################################################################################
# 4 Triang le Patterns
# for i in range(5):
#     for j in range(0,i+1):
#         print("*",end =" ")
#     print()

#################################################################################################################
#Write a progran to reverse the list as belowe*
# words = ["hi", "hello", "python"]
# # res = ["python", "hello", "hi"]
# rev =words[::-1]
# print(rev)

#################################################################################################################
#51 Write a progran to update the tupless
# l1 = (1, 2, 3, 4)
# l2 =(100, 200, 300)
# #o/p (1, 2, 3, 4, 100, 200, 300)
# output =l1 + l2
# print(output)

################################################################################################################
#2 Write a program to replace value present in nested dictionary.*
# inp ={'a': 108, 'b': {'m': 'nan','n': 'nose', 'o': 'ox','c':'cat'}}
# #Replace "nose" with "net"
# inp["b"]["n"]="net"
# print(inp)

################################################################################################################
#53 write a program to count the number of white spaces in a file. *
# count =0
# with open(r"D:\text.txt","r")as f:
#     f2 =f.read()
#     print(f2)
#     for i in f2 :
#         if i.isspace():
#             count+=1
# print(count)

################################################################################################################
#4 Grouping anagrams.**
#
# inp =["listen", "hello", "eat","desserts","silent", "peek", "ate", "keep", "tea", "stressed"]
#
# d= {}
# for name in inp:
#     key="".join(sorted(name))
#     if key not in d:
#         d[key]=[]
#     d[key].append(name)
#
# print(list(d.values()))
################################################################################################################

#59 Write a list comprehens ion to get a list of even numbers from 1-50**
# even =[i for i in range(1,51) if i%2==0]
# print(even)

################################################################################################################
#60 Find the longest non-repeated substring in the delow string
# s="This is a Programming language and Programming is fun"
# long =s.split()
# long_word =""
# len_word =0
# for i in long:
#     if long.count(i)==1 and len(i) >len_word:
#         long_word=i
#         len_word =len(long_word)
# print(long_word)

################################################################################################################
#61 write a program to find the duplicate elenents in the list without using inbuilt functions**
# names =['apple', 'google','apple', "yahoo", "google"]
# name =[]
# repeted= []
# for i in names :
#     if i not in name:
#         name.append(i)
#     else:repeted.append(i)
# print(repeted)

###############################################################################################################
#Write a program to count the number occurrences of each item in the list without using any inbuilt functions**
# names = ["apple", "google","apple","yahoo", "google", "facebook", 'gmail', 'yahoo','google']
# name ={}
# for i in names:
#     if i not in name:
#         name[i]=1
#     else:
#         name[i]+=i
# print(name)

###############################################################################################################
#instert a element in the middle of the list
# lis =[10,20,21,6,5]
# number =int(input("enter a num which needs to enter in the middle: "))
# lis.insert(len(lis)//2,number)
# print(lis)
############################################################################################################
#instert a element in the last of the list
# lis =[10,20,21,6]
# number =int(input("enter a number: "))
# lis.insert(len(lis),number)
# print(lis)
#############################################################################################################
#instert a element in the first of the list
# lis =[10,20,21,6]
# number = int(input("enter a number: "))
# lis.insert(0,number)
# print(lis)
##############################################################################################################
lis=[20,30,50]
#o/p =[10,20,30,40,50,60]
# lis2=[lis.insert(0,lis1[0]) elif lis for i in range(len(lis)) if lis1[i]<20]
for i in range(len(lis)):
    lis1 = [10, 40, 60]
    if lis1[i]<20:
        lis.insert(0,lis1[0])
    else:lis.extend(lis1[1:])
print(lis)

##############################################################################################################
# 74e600d3f2034049b102523ab2cf0d36






























