#Find out the sum of first n natural numbers
import time
print("Algorithm-1")

'''
Formula:
1 + 2+ 3 + .....  +n = n*(n+1)/2
Time Complexity of this algorithm is 0(1)
'''

num = int(input("Enter the integer till which you want to find the sum of:"))
start_time = time.time()
sum = num*(num+1)/2
end_time = time.time()
print(f"Sum is equal to {sum} and it took {end_time-start_time} seconds")