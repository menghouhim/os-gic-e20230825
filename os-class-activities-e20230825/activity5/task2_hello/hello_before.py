import threading
import time

def process1():
    print("H", end="")
    print("E", end="")

def process2():
    print("L", end="")
    print("L", end="")

def process3():
    print("O", end="")

if __name__ == "__main__":
    t1 = threading.Thread(target=process1)
    t2 = threading.Thread(target=process2)
    t3 = threading.Thread(target=process3)
    
    t1.start()
    t2.start()
    t3.start()
    
    t1.join()
    t2.join()
    t3.join()
    print()
