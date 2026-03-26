def linear_search(arr,key): #creay the function for linear search 
    for i in range(len(arr)): #for loop for check the each element 
        if arr[i] == key: #if the element is equal to key then print the index 
            return i #print the index 
    return -1 #else pritn not found 
arr = list(map(int,input().split())) #take the input of elements of list from user 
key = int(input()) #take the input of key 
result = linear_search(arr,key) #result of the program 
if result != -1: #if the result is not equal to -1 then print index 
    print(result)
else:
    print("Not found") #else print not found