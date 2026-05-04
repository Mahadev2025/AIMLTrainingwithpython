list=[1,2,4,5,6,7,8,9]
n = len(list)+1
expected = n*(n+1)//2
actual = sum(list)
print(expected-actual)
