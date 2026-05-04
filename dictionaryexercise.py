#count frequency of a element
# list=[1,2,2,3,3,3]
# def count_frequency(list):
#     frequency = {}
#     for item in list:
#         frequency[item] = frequency.get(item, 0)+1
#     return frequency
# print(count_frequency(list))

#find key with maximum value
# list={"a":10,"b":25,"c":15}
# def max_value_key(list):
#     return max(list,key=list.get)
# print(max_value_key(list))

#merge two dictionaries
#d1={"a":1,"b":2}
# d2={"b":3,"c":4}
# merged={**d1,**d2}
# print(merged)

#invert a dictionary
d={"a":1,"b":2}
inverted={v:k for k,v in d.items()}
print(inverted)