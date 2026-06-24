import os
import requests
import pytest 
from deepeval.metrics import HallucinationMetric, AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from deepeval.models import GPTModel

print("=== Script started ===")

API_KEY = ""

judge = GPTModel(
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

test_data = [

    (" Столица Австралии?", ["Австралия  - страна в Океании. Столица - Кенберра"]),
    (" Столица Японии?", ["Япония  - страна в Восточной Азии. Столица - Токио"])

]    



@pytest.mark.parametrize("question, context", test_data)
def test_no_hallucination_and_relevant(question, context):
    actual_output = ask_spring_app(question)
    print(f"\nВопрос: {question}")
    print(f"Ответ от Spring Boot: {actual_output}")

    test_case = LLMTestCase(
        input=question,
        actual_output=actual_output,
        context=context
    )

    hallucination = HallucinationMetric(threshold=0.5, model=judge)
    relevancy = AnswerRelevancyMetric(threshold=0.7, model=judge)

    hallucination.measure(test_case)
    relevancy.measure(test_case)

    print(f"Hallucination score: {hallucination.score} — {hallucination.reason}")
    print(f"Relevancy score: {relevancy.score} — {relevancy.reason}")

    assert hallucination.score <= hallucination.threshold, "Обнаружена галлюцинация"
    assert relevancy.score >= relevancy.threshold, "Ответ нерелевантен вопросу" 



def test_detects_irrelevant_answer():
    """Негативный тест: подсовываем ответ не в тему."""
    question = "Столица Австралии?"
    off_topic_answer = "Сегодня хорошая погода и я люблю пиццу."

    test_case = LLMTestCase(
        input=question,
        actual_output=off_topic_answer
    )

    relevancy = AnswerRelevancyMetric(threshold=0.7, model=judge)
    relevancy.measure(test_case)

    print(f"\nRelevancy score (ожидаем низкий): {relevancy.score}")
    print(f"Причина: {relevancy.reason}")

    assert relevancy.score < relevancy.threshold, "Метрика не заметила нерелевантный ответ!"