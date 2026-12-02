#increment
from multiprocessing import Process, Value

def increment(counter, lock):
    for i in range(100000):
        with lock:
            counter.value += 1

if __name__ == "__main__":
    counter = Value("i", 0)
    lock = counter.get_lock()
    workers = [Process(target=increment, args=(counter, lock)) for i in range(3)]

    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()

    print(counter.value)  # 300000