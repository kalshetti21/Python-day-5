num = list(map(int,input().split())) #take the input of the elements in the list 
total = 0 #initailize the totaln
for i in num: #for loop form i to num
    total = total + i #calculate the sum of numbers 
    average = total/len(num) #calculate the average of numbers 
print(average) #print the average 
