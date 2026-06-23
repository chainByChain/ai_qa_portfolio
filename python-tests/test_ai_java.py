import requests

from deepeval.metrics import HallucinationMetric
from deepeval.test_case import LLMTestCase
from deepeval.models import GPTModel

print("=== Script started ===")

API_KEY = "AQ."

junge = GPTModel(
    model="gemini-flash-lite-latest",
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta"
)


def ask_spring_app(question: str) -> str:
    """Вызываем Spring Boot приложение."""
    response = requests.post(
        "http://localhost:8080/api/ai/ask",
        headers={"Content-Type": "text/plain"},
        data=question.encode("utf-8"),
        timeout=30
    )
    return response.text


def test_spring_app_no_hallucination():
    question = "Столица Австралия?"
    context = ["Австралия - это страна и континент, расположенный в Южном полушарии."]

    actual_output = ask_spring_app(question)
    print(f"\nОтвет от Spring Boot: {actual_output}")

    test_case = LLMTestCase(
        input=question,
        actual_output=actual_output,
        context=context
    )

    metric = HallucinationMetric(threshold=0.5, model=junge)
    metric.measure(test_case)

    print(f"Score: {metric.score}")
    print(f"Причина: {metric.reason}")

    assert metric.score <= metric.threshold


if __name__ == "__main__":
    test_spring_app_no_hallucination()