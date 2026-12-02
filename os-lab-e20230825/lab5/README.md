# Lab 5 Report — Threads

- **Student Name:** Him Menghou
- **Student ID:** e20230825

## Summary
In this lab, I practiced using POSIX threads. I successfully created two worker threads and joined them in the main thread to ensure they finished before reading their results.

## Key Concepts
1. **Threads vs Processes:** Threads share the same address space (data, heap) but have their own stack.
2. **Completion:** The `pthread_join` function is necessary because it forces the main thread to wait until the worker thread finishes. Without it, main might read a result before it is calculated.
3. **Mutual Exclusion:** If two workers updated a shared variable simultaneously (like in `trace.csv`), a race condition could occur. A mutex (lock) is needed to protect the shared memory.
