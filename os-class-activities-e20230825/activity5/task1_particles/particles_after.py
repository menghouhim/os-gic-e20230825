import threading
import random
import time

buffer = []
MAX_PAIRS = 5
buffer_capacity = MAX_PAIRS * 2

empty_slots = threading.Semaphore(MAX_PAIRS)
full_slots = threading.Semaphore(0)
mutex = threading.Lock()
produced_count = 0
packaged_count = 0

def producer(machine_id):
    global produced_count
    pair_id = 0
    while True:
        pair_id += 1
        p1 = f"M{machine_id}-{pair_id}-P1"
        p2 = f"M{machine_id}-{pair_id}-P2"
        
        empty_slots.acquire()
        mutex.acquire()
        
        buffer.append(p1)
        buffer.append(p2)
        produced_count += 1
        
        mutex.release()
        full_slots.release()
        time.sleep(0.01)

def consumer():
    global packaged_count
    while True:
        full_slots.acquire()
        mutex.acquire()
        
        p1 = buffer.pop(0)
        p2 = buffer.pop(0)
        
        if p1.split("-")[1] != p2.split("-")[1]:
            print("Pairs are incorrect")
            break
            
        packaged_count += 1
        
        mutex.release()
        empty_slots.release()
        
        print(f"Produced pairs: {produced_count} | Packaged pairs: {packaged_count} | Buffer particles: {len(buffer)}")
        time.sleep(0.05)

if __name__ == "__main__":
    t1 = threading.Thread(target=producer, args=(1,), daemon=True)
    t2 = threading.Thread(target=producer, args=(2,), daemon=True)
    t3 = threading.Thread(target=consumer, daemon=True)
    
    t1.start()
    t2.start()
    t3.start()
    
    time.sleep(3)

