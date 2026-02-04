# def integersList(list,target):
    
#     index= target -1
#     myans=[]
#     while index > -1:
#         myans.append(list[index])
#         index-=1
#     for each in list:
#         if(each not in myans ):
#             myans.append(each)
#     return myans
        

# ans=integersList([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,19,20,21,22,23,24,25,26,27,28,29,30],17)
# print(ans)
def targetveliuOFList(list,target):
    
    i=0
    j=-1
    while i > j:
        sum = list[i] + list[j]
        if (sum ==target):
            return [i,j]
        elif (sum > target):
            j-=1
        elif (sum < target):
            i+=1
          
ans=targetveliuOFList([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19],5)
print(ans)