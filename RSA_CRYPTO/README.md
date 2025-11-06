# RSA Prime Factorization Tool

## Description
This Python script demonstrates **prime factorization** for RSA cryptography. It takes two prime numbers, multiplies them together, and then attempts to factor the result back into its original prime components.

This illustrates the fundamental security principle of RSA encryption: multiplying two large primes is easy, but factoring the product back into primes is computationally difficult.

## Features
- **Prime number validation**: Checks if numbers are truly prime
- **Prime factorization**: Finds two prime factors of a semiprime (product of two primes)
- **Performance timing**: Measures how long the factorization takes
- **Verification**: Confirms that the found factors multiply back to the original number

## Requirements
- Python 3.x
- Built-in libraries only (`time`, `math`)

## Usage

### Running the script
```bash
python rsa_crypto.py
```

### Example Session
```
Enter the first prime number: 13
Enter the second prime number: 17

Prime factors of 221 are: 13 and 17
Verification: 13 × 17 = 221
Both 13 and 17 are prime numbers

Time taken: 0.00001234 seconds
```

## How It Works

1. **Input**: User enters two numbers (intended to be primes)
2. **Multiplication**: Script calculates `num = first_num × sec_num`
3. **Factorization**: Searches for prime factors of `num`
4. **Validation**: Confirms both factors are prime
5. **Output**: Displays the factors and computation time

## Functions

### `is_prime(n)`
Checks if a number is prime using trial division up to √n.

**Parameters:**
- `n` (int): Number to check

**Returns:**
- `True` if prime, `False` otherwise

### `find_prime_factors(num)`
Finds two prime numbers that multiply to give the input number.

**Parameters:**
- `num` (int): The semiprime number to factor

**Returns:**
- `(p, q)` tuple if two prime factors found
- `None` if number is prime or not a semiprime

## Test Cases

| Input 1       | Input 2       | Product              | Expected Result              |
|---------------|---------------|----------------------|------------------------------|
| 1000003       | 1000033       | 1000036000099        | Factors: 1000003, 1000033    |
| 15485863      | 15485867      | 239814283428821      | Factors: 15485863, 15485867  |
| 32452843      | 32452867      | 1053190108395481     | Factors: 32452843, 32452867  |
| 49979687      | 49979693      | 2497946515221991     | Factors: 49979687, 49979693  |
| 1000000000039 | 1000000000061 | 1000000000100000000002379 | Factors: 1000000000039, 1000000000061 |

## Limitations

- **Non-prime input**: If you enter non-prime numbers, the script may not find valid prime factors
- **Computational complexity**: For very large primes (1000+ digits), factorization becomes impractical with this algorithm
- **Algorithm efficiency**: Uses simple trial division (O(√n)), not suitable for RSA-sized numbers (2048+ bits)

## RSA Context

In real RSA encryption:
- Two **very large** prime numbers (typically 1024-4096 bits) are multiplied
- The product (called **n** or the modulus) is made public
- The security relies on the difficulty of factoring **n** back into its prime components
- This script demonstrates the concept but uses small numbers for educational purposes

## Educational Purpose

This tool is for **learning and demonstration** only. Real RSA implementations use:
- Much larger prime numbers
- More sophisticated factorization protection
- Additional security measures
- Optimized cryptographic libraries

## Author
MUNCASTER

## License
Educational use only
