numbers = [10, 20, 30, 40, 50]
print(numbers)

print(numbers[0])
print(numbers[1])
print(numbers[2])


#negative indexing
print(numbers[-1])
print(numbers[-2])

#modifying list elements
numbers[1]=23
print(numbers[1])

#adding elements to list
numbers.append(60)
print(numbers)

#insert at spexific space
numbers.insert(2,40)
print(numbers)

#remove
numbers.remove(60)
print(numbers)

#remove last elment
numbers.pop()
print(numbers)

print(len(numbers))

for number in numbers:
    print(number)

    #slice
print(numbers[1:4])