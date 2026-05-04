# group elements by frequency
# list=[1,1,2,2,3,3]
# freq={}
# for item in list:
#     freq[item]=list.count(item)
# grouped={}
# for item,count in freq.items():
#     if count not in grouped:
#         grouped[count]=[]
#     grouped[count].append(item)
# print(grouped)
from enum import nonmember

from sets import result

#find first non repeating element
# list=[4,5,1,2,0,4]
#
# freq = {}
# for i in list:
#     freq[i]=freq.get(i,0)+1
#
# result=None
# for i in list:
#     if freq[i]==1:
#         result=i
#         break
# print(result)

#flatten nested list
nested=[[1,2],[3,4],[5]]
flat =[]
for sublist in nested:
    for i in sublist:
        flat.append(i)
print(flat)