import threading
import random
import time

buffer = []
MAX_PAIRS = 5
buffer_capacity = MAX_PAIRS * 2

def producer(machine_id):
    pair_id = 0
    while True:
        pair_id += 1
        p1 = f"M{machine_id}-{pair_id}-P1"
        p2 = f"M{machine_id}-{pair_id}-P2"
        
        if len(buffer) + 2 > buffer_capacity:
            print("The producing machine is broken")
            break
        
        buffer.append(p1)
        buffer.append(p2)
        time.sleep(0.01)

def consumer():
    while True:
        if len(buffer) < 2:
            print("The packaging machine is broken")
            break
        
        p1 = buffer.pop(0)
        p2 = buffer.pop(0)
        
        # Check if they belong to the same pair
        if p1.split("-")[1] != p2.split("-")[1]:
            print("Pairs are incorrect")
            break
        time.sleep(0.05)

if __name__ == "__main__":
    t1 = threading.Thread(target=producer, args=(1,), daemon=True)
    t2 = threading.Thread(target=producer, args=(2,), daemon=True)
    t3 = threading.Thread(target=consumer, daemon=True)
    
    t1.start()
    t2.start()
    t3.start()
    
    time.sleep(2)
