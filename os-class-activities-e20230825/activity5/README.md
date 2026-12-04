# Class Activity 5 - Semaphores

- **Student Name:** Him Menghou
- **Student ID:** e20230825
- **Programming Language Used:** Python

## Task 1A: Particle Pair Buffer Before Semaphores
- **Error observed:** The program crashed with "The packaging machine is broken" or "Pairs are incorrect".
- **Why this happened:** Without semaphores, the producer and consumer accessed the shared buffer at the same time. The consumer tried to read from an empty buffer, and particles from different pairs were mixed.

## Task 1B: Particle Pair Buffer After Semaphores
- **Number of producer machines:** 2
- **Buffer capacity:** 5 pairs (10 particles)
- **Semaphores used:** `empty_slots` (counts available spaces), `full_slots` (counts available pairs), `mutex` (protects buffer).
- **Error during normal operation:** None. The program ran correctly.

## Task 2A: HELLO Before Semaphores
- **Output before semaphores:** Unpredictable (e.g., "LHOEL", "HLELO").
- **Why this happened:** The threads ran concurrently, and the OS scheduler printed letters in random order.

## Task 2B: HELLO After Semaphores
- **Processes/threads used:** 3 threads
- **Semaphores used:** `start_h`, `after_e`, `after_l1`, `after_l2`.
- **Final output:** HELLO

## Questions
1. **Why does a producer wait before adding a pair?** To ensure there is space in the buffer (wait on `empty_slots`).
2. **Why does the consumer wait before removing a pair?** To ensure there is a pair available in the buffer (wait on `full_slots`).
3. **Which semaphore protects the critical section?** The `mutex` semaphore.
4. **How does your program verify P1 and P2 belong to the same pair?** By comparing the `pair_id` in the string format (e.g., `M2-17-P1` and `M2-17-P2`).
5. **Why can letters be in the wrong order without semaphores?** Threads execute concurrently, so the OS scheduler decides which thread runs first.
6. **Which synchronization step forces H to print before E, L, L, O?** The chain of semaphores: `start_h`, `after_e`, `after_l1`, `after_l2`.
7. **What could cause deadlock?** If two threads wait on each other's semaphores in a circular order (e.g., Producer waits for `full_slots` while Consumer waits for `empty_slots`).
