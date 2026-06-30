import time
import statistics
import requests

from concurrent.futures import ThreadPoolExecutor


URL = "http://localhost:8080/api/ai/ask"
QUESTION = "Какая процентная ставка по ипотеке?"


def test_java_concurrency_isolated():
    """Проверяем способность Spring Boot обрабатывать параллельные
    запросы НЕЗАВИСИМО от скорости внешнего LLM API."""
    health_url = "http://localhost:8080/api/ai/health"
    
    def ping():
        start = time.time()
        r = requests.get(health_url, timeout=10)
        return time.time() - start, r.status_code

    with ThreadPoolExecutor(max_workers=20) as executor:
        results = list(executor.map(lambda _: ping(), range(20)))
    
    times, statuses = zip(*results)
    print(f"Statuses: {list(statuses)}")

    print(f"20 параллельных health-check: max={max(times):.2f}s, все 200={all(s==200 for s in statuses)}")