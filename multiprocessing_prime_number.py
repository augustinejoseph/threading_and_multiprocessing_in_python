import multiprocessing
import math
import time

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def check_prime(number):
    result = is_prime(number)
    print(f"{number} is prime: {result}")

if __name__ == "__main__":
    numbers = [1000000007, 1000000009, 1000000021, 1000000033]
    processes = []

    start_time = time.time()

    for num in numbers:
        process = multiprocessing.Process(target=check_prime, args=(num,))
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    end_time = time.time()
    print(f"All checks done! Time taken: {end_time - start_time:.2f} seconds")