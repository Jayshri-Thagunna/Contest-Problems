#Chef calls a positive integer imperfect if it's divisible by either 2 or 5, but not both.

import sys

# Jitne test cases hain, utni baar loop chalega
t = int(input())

for _ in range(t):
    n = int(input())
    diff = 0
    
    while True:
        # Check n - diff agar positive hai
        low = n - diff
        if low > 0:
            # XOR logic
            # (div by 2) != (div by 5)
            if (low % 2 == 0) != (low % 5 == 0):
                print(diff)
                break
        
        # Check n + diff
        high = n + diff
        if (high % 2 == 0) != (high % 5 == 0):
            print(diff)
            break
            
        diff += 1