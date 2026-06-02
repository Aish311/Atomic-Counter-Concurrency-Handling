# Design Document: Atomic Token Increment Logic

This design document outlines the architecture and strategy for implementing a thread-safe, atomic token counter. This document is intended to help onboard new developers by explaining the initial thought process and architectural decisions made before the code was written.

## Problem Statement

The system requires a highly robust token counter that can accurately handle concurrent requests under heavy load. A standard read-modify-write pattern in Python is highly susceptible to race conditions (e.g., if two threads read the counter simultaneously, they will both increment the same base value and overwrite each other, resulting in dropped counts).

## Proposed Solution: Redis `INCR`

To completely eliminate race conditions, we will offload the locking mechanism to the data layer using Redis's native atomic operations.

Redis operates strictly single-threaded and natively supports an `INCR` command. When multiple requests hit the server simultaneously, Redis forces them into a queue and processes the increment operations one-by-one. This mathematically guarantees that no counts will ever be skipped or duplicated.

### Development & Testing Strategy

To streamline local development on Windows machines without requiring complex Docker or Redis server installations, the local development environment will utilize `fakeredis`. 

`fakeredis` is a Python library that acts identically to a real Redis server, exposing the exact same interface and handling atomic operations purely within Python's memory. This allows developers to test the architectural logic seamlessly. In a production environment, this can be swapped to a real Redis instance with a single line of configuration change.

## Implementation Steps

### 1. Dependencies
Add the necessary libraries for Redis interaction and testing:
- `redis`: The official Python Redis client.
- `fakeredis`: For local memory-based Redis simulation.
- `requests`: To power the concurrency testing suite.

### 2. Bot Backend (Flask App)
Modify the main Flask application (`app.py`) to serve the increment logic:
- Initialize a global `fakeredis.FakeStrictRedis()` instance.
- Expose a new POST route: `/increment-token`.
- Inside the route, execute the atomic `redis_client.incr('token_counter')` operation.
- Return the exact, newly incremented token count to the caller.

### 3. Concurrency Testing Suite
To mathematically prove the robustness of this design, we will build a dedicated testing script (`test_concurrency.py`).
- Utilize a `ThreadPoolExecutor`.
- Fire 500 concurrent requests to the `/increment-token` endpoint simultaneously across 100 threads.
- Compare the final counter value stored in the database to the total number of requests sent to verify a 100% success rate with 0 dropped counts.
