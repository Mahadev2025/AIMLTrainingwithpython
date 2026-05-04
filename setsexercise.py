#find the unique element
list1=[1,2,3,4]
list2=[3,4,5,6]
result=set(list1)^set(list2)
print(result)


#check if 2 list have common elements
# list1=[1,2,3]
# list2=[4,5,6]
# if set(list1)&set(list2):
#     print("yes")
# else:
#     print("no")

list1 = [1, 2, 3]
list2 = [3, 5, 6]
if set(list1) & set(list2):
    print("yes")
else:
    print("no")


