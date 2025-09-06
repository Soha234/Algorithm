
import time
print("Algorithm - 2")
print("Time Complexity: 0(n) because there is only one for loop")
num = int(input("Enter the integer till which you want to find the sum of:"))
start_time = time.time()
sum = 0
iteration_count = 0
for i in range (1, num+1):
    iteration_count += 1
    sum = sum + i
end_time = time.time()

print(f"Sum is = to {sum} and it took {end_time-start_time} secounds to complete and it looped in total {iteration_count} times")