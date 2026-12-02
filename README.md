# Inventory Hash Lab

A Flask web application that compares **Separate Chaining** with **Open Addressing (Linear Probing)** for an e-commerce inventory of product IDs.

## Run locally

1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):

   Windows:
   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the application:
   ```bash
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

## What the app demonstrates

- Product ID hashing and collision explanation.
- Live insertion visualizer: enter a product ID/name and watch both hash tables update.
- Separate chaining using a list of buckets.
- Open addressing using linear probing.
- Measured insertion and successful-search timings using `time.perf_counter()`.
- Big-O time and space comparison.
- A recommendation with trade-offs.

## Benchmark notes

The app generates the same SKU set for both implementations and uses the same deterministic set of successful lookup keys. Timings are machine- and run-dependent; run several times and compare broad trends rather than treating tiny differences as definitive. The open-addressing table must have spare capacity. The default load factor is approximately 0.5.
