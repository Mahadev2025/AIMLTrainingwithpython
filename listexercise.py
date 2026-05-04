#move all zeros to end
# list=[1,2,0,3,0,4,0]
# j=0
# for i in range(len(list)):
#     if list[i] != 0:
#         list[i], list[j] = list[j], list[i]
#         j+=1
# print(list)

#find pairs with given sum
list=[2,4,3,5,7,8]
target=7
seen=set()
for i in list:
    if target - i in seen:
        print(i,target-i)
    seen.add(i)