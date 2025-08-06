#WEEK 2 ASSIGNMENT

#Defined the code block as a function named data_structures
def data_structures():
    
    # 1: Create an empty list
    my_list = []
    print(f"Empty list: {my_list}")
    
    # 2:  Append (10,20,30,40) to my_list
    my_list.append(10)
    my_list.append(20)
    my_list.append(30)
    my_list.append(40)
    print(f"Appended list: {my_list}")
    
    # 3: Insert value 15 at the  second position in the list
    my_list.insert(1, 15)
    print(f"Inserted list: {my_list}")
    
    # 4: Extend my_list with another list(50,60,70)
    another_list = [70, 50, 60]
    my_list.extend(another_list)
    print(f"Another list: {another_list}")
    print(f"Extended list: {my_list}")
    
    # 5: Remove the last element from my_list
    my_list.pop(-1)
    print(f"Removed last element from my list: {my_list}")
    
    # 6: Sort my_list in ascending order
    my_list.sort()
    print(f"Sorted my list in Ascending order: {my_list}")
    
    # 7: Find and print the index of value 30 in my_list
    print("Find and Print the index of 30 in my list[[:", my_list.index(30))
    
data_structures()