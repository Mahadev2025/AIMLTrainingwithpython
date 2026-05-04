# #no duplicates
# numbers = {10, 20, 30, 40, 40}
# print(numbers)
#
# #add
# numbers.add(50)
# print(numbers)
#
# numbers.remove(50)
# print(numbers)
#
# for num in numbers:
#     print(num)
# print(len(numbers))

#union
set1={1,2,3}
set2={3,4,5}
result=set1.union(set2)
print(result)

#intersection
result=set1.intersection(set2)
print(result)

#difference
result=set1.difference(set2)
print(result)

#list to set
numbers=[1,2,3,4,5,6,6,6,7,8,7,8,9,10]
result=set(numbers)
print(result)

