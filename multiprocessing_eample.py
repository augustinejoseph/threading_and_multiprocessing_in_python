import multiprocessing
import time

def square(number):
    time.sleep(1)
    result = number ** 2
    print(f"Square of {number} is {result}")

def main():
    numbers = [1, 2, 3, 4]
    processes = []

    start_time = time.time()

    for num in numbers:
        process = multiprocessing.Process(target=square, args=(num,))
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    end_time = time.time()
    print(f"All processes done! Time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()