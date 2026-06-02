# Atomic Token Counter Demonstration

This project demonstrates how to safely handle a high volume of concurrent requests using an atomic counting mechanism. 

## The Problem (Race Conditions)
When multiple users try to click a button or increment a counter at the exact same millisecond, standard code will often read the same starting value, increment it, and overwrite each other. For example, if 500 users click at the same time, the server might only register 150 clicks because the other 350 overwrote each other. This is called a **Race Condition**.

## The Solution (Redis INCR)
To solve this, we use **Redis**, an in-memory datastore. Redis is single-threaded and natively supports an `INCR` operation. When Redis receives 500 requests at the same time, it strictly forces them into a queue and processes them one-by-one instantly. This guarantees that **0 counts are dropped**.

*Note: For ease of testing on Windows without a complex database installation, we use `fakeredis`, a Python library that perfectly mimics a real Redis server entirely within the application memory.*

---

## How to Test and Run the Demo

To make testing incredibly easy, we have provided an automated script that installs the dependencies, starts the server, and fires 500 concurrent requests instantly.

### Running the automated test:
1. Double-click the **`run_demo.bat`** file located in this folder.
2. The terminal will appear, start the server, and run the test.
3. You will see that exactly 500 requests were successfully handled, and the final token count is exactly `500`.

### Manual Testing:
If you prefer to run it manually:
1. Open a terminal in the `bot-backend` folder.
2. Run `pip install -r requirements.txt`.
3. Start the server by running `python app.py`.
4. Open a *second* terminal in the `bot-backend` folder.
5. Run the stress test by running `python test_concurrency.py`.

## Folder Structure
- **`bot-backend/`**: The main folder containing the project files.
  - **`app.py`**: The minimal Flask server containing the `fakeredis` setup and the `/increment-token` logic.
  - **`test_concurrency.py`**: The Python script that uses 100 threads to fire 500 requests simultaneously to test the race conditions.
  - **`requirements.txt`**: The required libraries to run this project.
- **`run_demo.bat`**: The 1-click script to run the entire demonstration automatically.
