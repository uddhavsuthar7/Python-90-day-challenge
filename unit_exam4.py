
# q no.2-->
# s = "aaabbcccc"
# def repeatedOfcharacters(mylist):
#     for "a" in mylist:
#         print(mylist)
    
    
# repeatedOfcharacters(s)   

# q no. 7 -->
# ary=[
#  [1, 2, 3],
#  [4, 5, 6],
#  [7, 8, 9]
# ]
# def degrees(mylist):
#     f=0
#     s=1
#     t=2
#     list=[]
#     sekndlist=[]
#     thardlist=[]
#     for arylist in mylist:
#         f=0
#         s=1
#         t=2
#         list=[]
#         sekndlist=[]
#         thardlist=[]
#         total=0
#         for degreeslist in arylist:
#             total=degreeslist[f]
#             list.append(total)
#         print(list)
#         total=0
#         for degreeslist in arylist:
#             total=degreeslist[s]
#             sekndlist.append(total)
#         print(list)
#         total=0
#         for degreeslist in arylist:
#             total=degreeslist[t]
#             thardlist.append(total)
#         print(list)
        
# degrees(ary)

# q no.3-->
nums = [1, 2, 3, 4]
def ReturnOfList(mylist):
    i=1
    list=[]
    for manlist in mylist:
        i*=manlist
        sum=i
        
        
    for manlist in mylist:
        list.append(sum/manlist)
    print(list)      
# ReturnOfList(nums)
# q no.4
# nums = [3, 4, 5, 1]
# def smallestMissing(numlist):
#     numlist.sort()
#     i=0
#     for smallestlist in numlist:
#         if (i>smallestlist):
            
#     print(smallestlist)
    
# smallestMissing(nums)


# q no. 1

# s = "abcabcbbd"
# def longest_substring(s):
#     temp = ""
#     max_len = 0

#     for ch in s:
#         if ch in temp:
#             temp = temp[temp.index(ch) + 1:]

#         temp += ch
#         max_len = max(max_len, len(temp))

#     return max_len
# ans=longest_substring(s)
# print(ans)

# def primenumOfList(x):
#     for mainlist in range(2,x):
#         if (mainlist**mainlist > x or mainlist):
#             return True
#         else:
#             return False
    
# ans=primenumOfList()
# print(ans)

import numpy as np
def maxveliyu(list):
    listOfArry=np.array(list) 
    maxlist= np.max(listOfArry)
    return(maxlist)
     
     
list=[1,2,3,4,5,6,7]
maxlist = maxveliyu(list)
print(maxlist)