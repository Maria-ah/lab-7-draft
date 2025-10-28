# Function 1: Rotate the Array
# This function creates an array of a specified size, fills it with numbers starting from `starting_integer` and increasing by 3,
# then rotates elements at even indices 2 positions to the left.

def rotate_the_array(array_size, starting_integer):
      #original array
      the_array = [0] * array_size
      for i in range(array_size):
         the_array[i] = starting_integer + 3 * i
      #rotating the array
      for i in range(0, array_size - 2, 2):
         temp = the_array[i]
         the_array [i] = the_array [i + 2]
         the_array [i + 2] = temp
      return the_array

#calling the function 
array_size = int(input("Enter the size of the array: "))
starting_integer = int(input("Enter the starting integer: "))
print("The original array is:", [starting_integer + 3 * i for i in range(array_size)])
print("The rotated array is:", rotate_the_array(array_size, starting_integer))
    


