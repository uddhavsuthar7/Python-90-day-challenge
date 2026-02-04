# q1------>>
# arr =[1,2,3,4,5,6,7]
# def non_decreasinglist(arrlist):
#     arrlen= len(arr)

#     f=0
#     s=1
#     while s < arrlen:
#         if(arrlist[f]>arrlist[s]):
#             return False
#         f+=1
#         s+=1
#     return True

# ans=non_decreasinglist(arr)
# print(ans)

# q2 ---------->
# nums = [-27,-3,-2]
# def largestOfList(numslist):
#     f=0
#     high=float("-inf")
#     for largest in numslist:
#         if(high < largest ):
#             high = largest
#             f+=1
#     print(high)
# largestOfList(nums)

# q3------>>
# nums = [1,-3,-9,5,6,8]
# def largestOfList(numslist):
#     counter=0
#     for plishnum in numslist:
#         if(plishnum>0):
#             counter+=1
#     print(counter)

# largestOfList(nums)

# q4-------->>
def vowels(vowelslist):
    counter=0
    for each in vowelslist:
        if(each =="a" ):
            counter+=1
        if(each =="e" ):
            counter+=1
        if(each =="i" ):
            counter+=1
        if(each =="o" ):
            counter+=1
        if(each =="u" ):
            counter+=1
    print(counter) 

vowels("uddhav")

Input = "(]"

stack = []
def checkValidBracket(input):
    
    for x in input:
        if(x == "(" or x == "[" or x == "{"):
            stack.append(x)
        else:
            MyTopCurrentValue = stack[-1]
            if(x == ")" or x == "]" or x == "}" and MyTopCurrentValue == "(" or MyTopCurrentValue == "[" or MyTopCurrentValue == "{"):
                stack.pop()
            else:
                return False
        # if (x == "["):
        #     stack.append(x)
        # else:
        #     TopCurrentValue = stack[-1]
        #     if(x == "]" and TopCurrentValue == "]"):
        #         stack.pop()
        #     else:
        #         return False
                
    if(len(stack)== 0):
        return True
    else:
        return False
    # return True/ False 

# ans = checkValidBracket(Input)
# print(ans)