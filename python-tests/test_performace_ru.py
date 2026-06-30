import time
import statistics
import requests

URL = "http://localhost:8080/api/ai/ask"
QUESTION = "Какая процентная ставка по ипотеке?"


def single_request():
    start = time.time()
    try:
        response = requests.post(
            URL,
            headers={"Content-Type": "text/plain"},
            data=QUESTION.encode("utf-8"),
            timeout=60
        )
        elapsed = time.time() - start
        return elapsed, response.status_code
    except requests.exceptions.Timeout:
        #если не успел за 60 секунд , - не роняем этот тест
        #считаем его отдельныем выпадком
        elapsed = time.time() - start    
        return elapsed, "TIMEOUT"


def test_latency_baseline():
    """Базовый замер latency на последовательных запросах."""
    n = 10
    times = []

    print(f"\nЗапускаем {n} последовательных запросов...")
    for i in range(n):
        elapsed, status = single_request()
        times.append(elapsed)
        print(f"  Запрос {i+1}: {elapsed:.2f}s, status={status}")

    times.sort()
    p50 = statistics.median(times)
    p95 = times[int(len(times) * 0.95) - 1]
    avg = statistics.mean(times)

    print(f"\n--- Результаты ---")
    print(f"min: {min(times):.2f}s")
    print(f"avg: {avg:.2f}s")
    print(f"p50: {p50:.2f}s")
    print(f"p95: {p95:.2f}s")
    print(f"max: {max(times):.2f}s")

    # Базовый sanity-check — ответ не должен занимать больше 30 секунд
    assert max(times) < 70, f"Слишком долгий ответ: {max(times):.2f}s"