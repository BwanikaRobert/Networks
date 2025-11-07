import time
import math

def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def find_prime_factors(num):
    """Find two prime factors that multiply to give num"""
    # Check if the number itself is prime (can't be factored into two primes)
    if is_prime(num):
        return None
    
    # Try to find prime factors
    max_iterations = int(math.sqrt(num)) + 1
    progress_interval = max(1, max_iterations // 100)  # Update every 1%
    
    print(f"\nSearching for prime factors up to {max_iterations:,}...")
    print("Progress: ", end="", flush=True)
    
    for i in range(2, max_iterations):
        # Show progress every 1%
        if i % progress_interval == 0:
            percentage = (i / max_iterations) * 100
            print(f"\rProgress: {percentage:.1f}% (checking {i:,})", end="", flush=True)
        
        if num % i == 0:
            factor1 = i
            factor2 = num // i
            
            # Check if both factors are prime
            print(f"\rProgress: 100.0% - Found potential factors!        ")
            print(f"Verifying if {factor1:,} and {factor2:,} are both prime...")
            
            if is_prime(factor1) and is_prime(factor2):
                return (factor1, factor2)
    
    print(f"\rProgress: 100.0% - Complete                    ")
    return None

# Input the number
first_num = int(input("Enter the first prime number: "))
sec_num = int(input("Enter the second prime number: "))
num=first_num*sec_num
# Start timing
start_time = time.time()

# Find prime factors
prime_factors = find_prime_factors(num)

# End timing
end_time = time.time()
elapsed_time = end_time - start_time

# Display results
if prime_factors:
    p, q = prime_factors
    print(f"\nPrime factors of {num} are: {p} and {q}")
    print(f"Verification: {p} × {q} = {p * q}")
    print(f"Both {p} and {q} are prime numbers")
else:
    if is_prime(num):
        print(f"\n{num} is a prime number itself and cannot be factored into two primes")
    else:
        print(f"\n{num} cannot be expressed as a product of exactly two prime numbers")
        print("(It may have more than 2 prime factors or non-prime factors)")

print(f"\nTime taken: {elapsed_time:.8f} seconds")
