from flask import Flask, render_template, request, jsonify
from time import perf_counter
import random

app = Flask(__name__)

class ChainingHashTable:
    def __init__(self, capacity):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]

    def _index(self, key):
        return sum(ord(c) for c in key) % self.capacity

    def insert(self, key, value):
        bucket = self.table[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return "updated"
        bucket.append((key, value))
        return "inserted"

    def search(self, key):
        for k, value in self.table[self._index(key)]:
            if k == key:
                return value
        return None

    def snapshot(self):
        return [{"index": i, "items": [{"id": k, "name": v} for k, v in bucket]}
                for i, bucket in enumerate(self.table)]

class LinearProbingHashTable:
    def __init__(self, capacity):
        self.capacity = capacity
        self.keys = [None] * capacity
        self.values = [None] * capacity

    def _index(self, key):
        return sum(ord(c) for c in key) % self.capacity

    def insert(self, key, value):
        index = self._index(key)
        for _ in range(self.capacity):
            if self.keys[index] is None:
                self.keys[index], self.values[index] = key, value
                return "inserted"
            if self.keys[index] == key:
                self.values[index] = value
                return "updated"
            index = (index + 1) % self.capacity
        return "full"

    def search(self, key):
        index = self._index(key)
        for _ in range(self.capacity):
            if self.keys[index] is None:
                return None
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.capacity
        return None

    def snapshot(self):
        return [{"index": i, "id": self.keys[i], "name": self.values[i]}
                for i in range(self.capacity)]

# Small live demo tables. The user can insert products and see both structures change.
LIVE_CAPACITY = 7
live_chaining = ChainingHashTable(LIVE_CAPACITY)
live_probing = LinearProbingHashTable(LIVE_CAPACITY)

def live_state():
    return {
        "capacity": LIVE_CAPACITY,
        "chaining": live_chaining.snapshot(),
        "open_addressing": live_probing.snapshot()
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/live/insert", methods=["POST"])
def live_insert():
    data = request.get_json(silent=True) or {}
    product_id = str(data.get("product_id", "")).strip().upper()
    product_name = str(data.get("product_name", "")).strip()
    if not product_id or not product_name:
        return jsonify({"error": "Enter both a product ID and product name."}), 400
    if len(product_id) > 24 or len(product_name) > 40:
        return jsonify({"error": "Product ID must be up to 24 characters and name up to 40 characters."}), 400

    chain_status = live_chaining.insert(product_id, product_name)
    probe_status = live_probing.insert(product_id, product_name)
    if probe_status == "full":
        return jsonify({"error": "Open-addressing table is full. Reset the visualizer and try fewer products."}), 400
    return jsonify({
        "message": "Product " + ("updated" if chain_status == "updated" else "inserted") + " in both hash tables.",
        "product_id": product_id,
        "hash_index": live_chaining._index(product_id),
        "chaining_status": chain_status,
        "open_status": probe_status,
        **live_state()
    })

@app.route("/live/reset", methods=["POST"])
def live_reset():
    global live_chaining, live_probing
    live_chaining = ChainingHashTable(LIVE_CAPACITY)
    live_probing = LinearProbingHashTable(LIVE_CAPACITY)
    return jsonify({"message": "Visualizer reset.", **live_state()})

class BenchmarkChaining:
    def __init__(self, capacity):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]
    def _index(self, key):
        return hash(key) % self.capacity
    def insert(self, key, value):
        bucket = self.table[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
    def search(self, key):
        for k, value in self.table[self._index(key)]:
            if k == key:
                return value
        return None

class BenchmarkProbing:
    def __init__(self, capacity):
        self.capacity = capacity
        self.keys = [None] * capacity
        self.values = [None] * capacity
    def _index(self, key):
        return hash(key) % self.capacity
    def insert(self, key, value):
        index = self._index(key)
        for _ in range(self.capacity):
            if self.keys[index] is None or self.keys[index] == key:
                self.keys[index], self.values[index] = key, value
                return True
            index = (index + 1) % self.capacity
        return False
    def search(self, key):
        index = self._index(key)
        for _ in range(self.capacity):
            if self.keys[index] is None:
                return None
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.capacity
        return None

def benchmark(product_count, capacity, searches):
    ids = [f"SKU-{i:06d}" for i in range(product_count)]
    products = {key: f"Product {i + 1}" for i, key in enumerate(ids)}
    chaining, probing = BenchmarkChaining(capacity), BenchmarkProbing(capacity)

    start = perf_counter()
    for key, value in products.items():
        chaining.insert(key, value)
    chain_insert_ms = (perf_counter() - start) * 1000

    start = perf_counter()
    for key, value in products.items():
        probing.insert(key, value)
    probe_insert_ms = (perf_counter() - start) * 1000

    rng = random.Random(42)
    search_keys = [ids[rng.randrange(product_count)] for _ in range(searches)]
    start = perf_counter()
    for key in search_keys:
        chaining.search(key)
    chain_search_ms = (perf_counter() - start) * 1000

    start = perf_counter()
    for key in search_keys:
        probing.search(key)
    probe_search_ms = (perf_counter() - start) * 1000
    sample = ids[min(7, product_count - 1)]
    return {
        "product_count": product_count, "capacity": capacity,
        "load_factor": round(product_count / capacity, 3), "searches": searches,
        "chaining": {"insert_ms": round(chain_insert_ms, 4), "search_ms": round(chain_search_ms, 4),
                     "sample_product": chaining.search(sample), "sample_id": sample},
        "open_addressing": {"insert_ms": round(probe_insert_ms, 4), "search_ms": round(probe_search_ms, 4),
                            "sample_product": probing.search(sample), "sample_id": sample}
    }

@app.route("/benchmark", methods=["POST"])
def run_benchmark():
    data = request.get_json(silent=True) or {}
    try:
        count, capacity, searches = int(data.get("count", 5000)), int(data.get("capacity", 10007)), int(data.get("searches", 10000))
        if not 10 <= count <= 50000:
            raise ValueError("Product count must be between 10 and 50,000.")
        if not count < capacity <= 100003:
            raise ValueError("Capacity must be greater than product count and no more than 100,003.")
        if not 100 <= searches <= 200000:
            raise ValueError("Search operations must be between 100 and 200,000.")
        return jsonify(benchmark(count, capacity, searches))
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400

if __name__ == "__main__":
    app.run(debug=True)
