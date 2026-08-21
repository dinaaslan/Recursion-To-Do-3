#Recursive Binary Search:
#$Given a sorted array and a value, recursively determine whether value is found within array.
#rBinarySearch([1,3,5,6],4) = false;
#rBinarySearch([4,5,6,8,12],5) = true.

def re_search(arr, value):
#base case 1 if the array is empty the value cant be in it 
    if len(arr) == 0:
        return False 
    #finding the middle of the array 
    mid_index =len(arr)//2 
    mid_value= arr[mid_index]
#base case 2 when we find the middle of the array 
    if mid_value ==value: 
        return True 
#if the middle value is smaller, the value is in the right half of the array
    elif mid_value < value:
        right_half = arr[mid_index + 1:]
        return re_search(right_half, value)
#if the middle value is bigger, the value is in the left half of the array 
    else:
        left_half =arr[:mid_index]
        return re_search(left_half, value)

print(re_search([1,3,5,6],4))
print(re_search([4, 5, 6, 8, 12], 5)) 

#Greatest Common Factor: the largest integer dividing evenly into both
#if the numbers are equal, the number is the gcf 
#if num1 is bigger, sutract num2 from it and try again 
#if num2 is bigger, subtract num1 from it and try again 


def gcf(num1, num2): 
#base case: once num2 becomes 0, num1 is the gcf 
    if num2 == 0: 
        return num1
#Recursive case: swap the numbers, and replace num2 with the remainder 
    return gcf(num2, num1 % num2)
print (gcf(12,18))
