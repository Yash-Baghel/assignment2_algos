
# Assortment of small programs. Run functions individually or use the CLI menu.
# Try editing inline with VS Code and compare Copilot's suggestions.

import math
from collections import Counter

def factors(n: int):
    res = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            res.append(i)
            if i != n // i:
                res.append(n//i)
    return sorted(res)

def strings_equal(a: str, b: str) -> bool:
    return a == b

def char_frequency(s: str, ch: str) -> int:
    return sum(1 for c in s if c == ch)

def count_vowels(s: str) -> int:
    return sum(1 for c in s.lower() if c in "aeiou")

def divisible_in_range(divisor: int, start: int, end: int):
    return [x for x in range(start, end+1) if x % divisor == 0]

def factorial_recursive(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial_recursive(n-1)

def factorial_iterative(n: int) -> int:
    res = 1
    for i in range(2, n+1):
        res *= i
    return res

def fib_recursive(n: int) -> int:
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

def fib_iterative(n: int):
    a, b = 0, 1
    seq = []
    for _ in range(n):
        seq.append(a)
        a, b = b, a+b
    return seq

def welcome_if_in_list(name: str, names):
    return "Welcome" if name in names else "See you next time"

def is_prime(n: int) -> bool:
    if n < 2: return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primes_in_range(start: int, end: int):
    return [x for x in range(max(2,start), end+1) if is_prime(x)]

def sieve_primes(n: int):
    sieve = [True]*(n+1)
    sieve[:2] = [False, False]
    p = 2
    while p*p <= n:
        if sieve[p]:
            for k in range(p*p, n+1, p):
                sieve[k] = False
        p += 1
    return [i for i, v in enumerate(sieve) if v]

def is_perfect(n: int) -> bool:
    if n < 2: return False
    s = 1
    p = 2
    while p*p <= n:
        if n % p == 0:
            s += p
            if p != n//p:
                s += n//p
        p += 1
    return s == n

def palindrome_number(n: int) -> bool:
    return str(n) == str(n)[::-1]

def is_pangram(sentence: str) -> bool:
    s = set(ch.lower() for ch in sentence if ch.isalpha())
    return all(chr(ord('a')+i) in s for i in range(26))

def are_anagrams(a: str, b: str) -> bool:
    return Counter(a.replace(" ","").lower()) == Counter(b.replace(" ","").lower())

def char_frequency_map(s: str):
    return dict(Counter(s))

def is_armstrong(n: int) -> bool:
    digits = list(map(int, str(n)))
    p = len(digits)
    return sum(d**p for d in digits) == n

def armstrong_in_range(start: int, end: int):
    return [x for x in range(start, end+1) if is_armstrong(x)]

def improve_prime_timing(n: int):
    # Use sieve and return count of primes up to n
    return len(sieve_primes(n))

def word_frequency(sentence: str):
    words = [w.strip(".,!?;:").lower() for w in sentence.split()]
    return dict(Counter(w for w in words if w))

def reverse_each_word(sentence: str):
    return " ".join(w[::-1] for w in sentence.split())

def strong_password(pw: str) -> bool:
    has_upper = any(c.isupper() for c in pw)
    has_lower = any(c.islower() for c in pw)
    has_digit = any(c.isdigit() for c in pw)
    has_special = any(not c.isalnum() for c in pw)
    return has_upper and has_lower and has_digit and has_special

def atoi(s: str) -> int:
    s = s.strip()
    if not s: return 0
    sign = 1
    i = 0
    if s[0] in "+-":
        sign = -1 if s[0] == '-' else 1
        i += 1
    num = 0
    while i < len(s) and s[i].isdigit():
        num = num*10 + (ord(s[i]) - ord('0'))
        i += 1
    return sign * num

if __name__ == "__main__":
    # Example demo for 7 tasks
    print("Factors of 28:", factors(28))
    print("Strings equal? 'abc' vs 'Abc':", strings_equal('abc','Abc'))
    print("Char freq of 'a' in 'banana':", char_frequency('banana','a'))
    print("Vowels in 'Hello World':", count_vowels('Hello World'))
    print("Divisible by 7 in [1..50]:", divisible_in_range(7,1,50))
    print("Factorial 6 (rec, iter):", factorial_recursive(6), factorial_iterative(6))
    print("Fibonacci iterative 10:", fib_iterative(10))
    print("Primes [1..50]:", primes_in_range(1,50))
    print("Is perfect 28:", is_perfect(28))
    print("Palindrome 12321:", palindrome_number(12321))
    print("Pangram check:", is_pangram('The quick brown fox jumps over a lazy dog'))
    print("Anagram listen/silent:", are_anagrams('listen','silent'))
    print("Char map 'apple':", char_frequency_map('apple'))
    print("Armstrong 153:", is_armstrong(153))
    print("Armstrong [1..1000]:", armstrong_in_range(1,1000))
    print("Primes up to 1e5 (count):", improve_prime_timing(100000))
    print("Word freq:", word_frequency('Hello hello world, world!'))
    print("Reverse each word:", reverse_each_word('Hi there friend'))
    print("Strong password 'Abc!1234':", strong_password('Abc!1234'))
    print("atoi('  -42xyz'):", atoi('  -42xyz'))
