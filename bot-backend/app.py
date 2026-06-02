from flask import Flask, jsonify
from flask_cors import CORS
import fakeredis

app = Flask(__name__)
CORS(app) # Allow all origins for easier testing

# Initialize fakeredis client
# This acts exactly like a real Redis server, but runs purely in memory within Python.
# It is perfect for demonstrating the atomic nature of Redis without needing to install Redis.
redis_client = fakeredis.FakeStrictRedis(decode_responses=True)

@app.route('/increment-token', methods=['POST'])
def increment_token():
    try:
        # Atomic increment using Redis INCR
        # Redis inherently handles race conditions, so no matter how many
        # concurrent requests come in, no tokens will be skipped or duplicated.
        new_count = redis_client.incr('token_counter')
        return jsonify({'success': True, 'token_count': new_count})
    except Exception as e:
        print(f"Increment error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    # Run the server on port 5001
    app.run(host='0.0.0.0', port=5001, debug=True, use_reloader=False)
