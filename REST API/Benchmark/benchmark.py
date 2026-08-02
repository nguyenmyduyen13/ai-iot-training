import time
import requests

N = 100


def run_benchmark(city="Hanoi"):

    # ---------------- WITHOUT CACHE ----------------
    url = f"http://127.0.0.1:5000/api/weather?city={city}&cache=false"

    total_without = 0

    for _ in range(N):

        start = time.perf_counter()

        response = requests.get(url)

        response.raise_for_status()

        total_without += time.perf_counter() - start

    # ---------------- WITH CACHE ----------------
    url = f"http://127.0.0.1:5000/api/weather?city={city}&cache=true"

    total_with = 0

    cache_hits = 0

    for _ in range(N):

        start = time.perf_counter()

        response = requests.get(url)

        response.raise_for_status()

        total_with += time.perf_counter() - start

        data = response.json()

        if data["from_cache"]:
            cache_hits += 1

    return {

        "without_total": round(total_without, 3),

        "without_avg": round(total_without / N * 1000, 2),

        "with_total": round(total_with, 3),

        "with_avg": round(total_with / N * 1000, 2),

        "cache_hits": cache_hits,

        "speedup": round(total_without / total_with, 2)

    }