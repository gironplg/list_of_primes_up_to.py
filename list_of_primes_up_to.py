# Author: Gabriel Giron plata
# GitHub username: gironplg
# Date: 5/13/2026
# Description:This code takes one integer input from the user which takes
# the limit of the input and returns a list of all the primes up to and
# including the limit,the parameter should be 100.

def list_of_primes_up_to(limit=100):

    if limit < 2:
        return []

    is_prime = [True] * (limit + 1)
    is_prime[0] = False
    is_prime[1] = False

    for i in range(4, limit + 1, 2):
        is_prime[i] = False

    divisor = 3
    while divisor <= limit ** 0.5:
        if is_prime[divisor]:
            for multiple in range(divisor * 2, limit + 1, divisor):
                is_prime[multiple] = False

        divisor += 2

    primes = [i for i in range(limit + 1) if is_prime[i]]

    return primes

user_limit = int(input("Enter the upper limit: "))

result = list_of_primes_up_to(user_limit)

print("Prime numbers up to", user_limit, ":")
print(result)
