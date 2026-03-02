import sys

# # This makes input() slightly faster, which helps Python users
# input = sys.stdin.readline 

# def solve():
#     # 1. READ YOUR DATA HERE
#     # Example: A, B = map(int, input().split())

    
#     # 2. DO YOUR LOGIC HERE (The "Blackjack" part)
#     # result = A + B
    
#     # 3. PRINT THE ANSWER
#     # print(result)
#     pass

# solve()





tokens = list(map(int, sys.stdin.buffer.read().split()))
N = tokens[0]
Q = tokens[1]

known_iters = tokens[2:N+2]
print(known_iters)
a1 = known_iters[0]
a2 = known_iters[1]

for i in tokens[2+N:]:
    print(i)
    ai = (i-1)*5 + a1
    print(ai)


# for  in Q:
#     print()

















# Q = lines to print

# # # Input: N, and Q
# # 1 <= N  <= 10**5 
# # 2**(i-1)             1 <= a[i]  <= 10**9, a[i] < a[i=1]

# n_max = 10**5
 


# for i in (1, n_max+1):
#     deal = i-1
#     milk_offer =  2**deal

# a_max = 10**9 

# for ai in (1, a_max+1):