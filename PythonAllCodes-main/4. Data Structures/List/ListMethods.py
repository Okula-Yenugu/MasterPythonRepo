list1 = [3, 1, 4]
list1.append(5)
print("After append ",list1)
list1.insert(2, 24)
print("After Insert ",list1)


list1.remove(4)
print("After remove ",list1)
list1.sort()
print("After sort ",list1)
list1.pop()  #has return type too
print("After pop ",list1)
#using index in pop
list1.pop()
print("After one more pop ",list1)
list1.clear()
print("After clear ",list1)

a= (1,2,3,4,"okula")
print(a)


#reverse ,sort ,reverse default sorting order etc
list1.reverse()
print("After reverse ",list1)
list1.sort(reverse=True)
print("After sort in reverse order ",list1)

#sort
list1.sort()
print("After sort ",list1)
# reverse
list1.reverse()
print("After reverse ",list1)
#  default sorting order etc
list1.sort(reverse=True)
print("After sort in reverse order ",list1)


#add a new file on copy of list ..using slicing and copy 
list2 = [3, 1, 4]
list_copy1 = list2[:]  # using slicing
list_copy2 = list2.copy()  # using copy method
print("Original List: ", list2) 
print("Copy using slicing: ", list_copy1)
print("Copy using copy method: ", list_copy2)


#Nested List and Matrix concept
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Nested List: ", nested_list)
# Accessing elements
print("Element at (0,0): ", nested_list[0][0])  #
print("Element at (1,2): ", nested_list[1][2])  #
print("Element at (2,1): ", nested_list[2][1])  #
# Iterating through nested list
for sublist in nested_list:
    for item in sublist:
        print(item, end=' ')
    print()
# Matrix addition
matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matrix2 = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for i in range(len(matrix1)):
    for j in range(len(matrix1[0])):
        result[i][j] = matrix1[i][j] + matrix2[i][j]
print("Matrix Addition Result: ", result)
# Matrix multiplication
matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matrix2 = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for i in range(len(matrix1)):
    for j in range(len(matrix2[0])):
        for k in range(len(matrix2)):
            result[i][j] += matrix1[i][k] * matrix2[k][j]