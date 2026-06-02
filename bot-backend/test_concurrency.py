import requests
from concurrent.futures import ThreadPoolExecutor
import time

URL = 'http://localhost:5001/increment-token'
TOTAL_REQUESTS = 500

def make_request():
    try:
        response = requests.post(URL)
        return response.json()
    except Exception as e:
        return {'error': str(e)}

def main():
    print(f"Starting concurrency test with {TOTAL_REQUESTS} concurrent requests...")
    start_time = time.time()
    
    # Fire all requests at once using a ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=100) as executor:
        results = list(executor.map(lambda _: make_request(), range(TOTAL_REQUESTS)))
    
    elapsed = time.time() - start_time
    print(f"Finished in {elapsed:.2f} seconds.")
    
    # Process results
    success_count = 0
    errors = []
    max_token_count = 0
    
    for r in results:
        if r.get('success'):
            success_count += 1
            count = int(r.get('token_count', 0))
            if count > max_token_count:
                max_token_count = count
        else:
            errors.append(r)
            
    print(f"\n--- Results ---")
    print(f"Total Requests Sent: {TOTAL_REQUESTS}")
    print(f"Successful Requests: {success_count}")
    print(f"Dropped/Failed Requests: {TOTAL_REQUESTS - success_count}")
    print(f"Final Token Counter Value: {max_token_count}")
    
    if errors:
        print(f"\nErrors encountered: {len(errors)}")
        print(f"Sample error: {errors[0]}")
        
    if success_count == TOTAL_REQUESTS and max_token_count == TOTAL_REQUESTS:
        print("\nSUCCESS: Atomic counter handled all concurrent requests flawlessly! No race conditions detected.")
    else:
        print("\nFAILURE: Race conditions or server errors detected. Counts do not match.")

if __name__ == '__main__':
    main()
