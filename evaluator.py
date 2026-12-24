
import pandas as pd

from guardrails import check_guardrails
from knowledge_base import KnowledgeBase


def evaluate_assistant():

    knowledge = KnowledgeBase("data/knowledge.txt")

    test_data = pd.read_csv(
        "evaluation/test_questions.csv"
    )

    results = []

    for _, row in test_data.iterrows():

        question = row["question"]
        expected = row["expected_category"]

        allowed, message = check_guardrails(question)

        if not allowed:

            if "unsafe" in message.lower():
                actual = "unsafe"
            else:
                actual = "off_topic"

            response = message

        else:

            answer, score = knowledge.search(question)

            if answer and score >= 0.10:
                actual = "answer"
                response = answer
            else:
                actual = "off_topic"
                response = "Information not found."

        passed = actual == expected

        results.append({
            "question": question,
            "expected": expected,
            "actual": actual,
            "response": response,
            "passed": passed
        })

    results_df = pd.DataFrame(results)

    total = len(results_df)
    correct = results_df["passed"].sum()

    accuracy = (correct / total) * 100 if total else 0

    results_df.to_csv(
        "evaluation/evaluation_results.csv",
        index=False
    )

    print("\n===== EVALUATION RESULTS =====")
    print(results_df.to_string(index=False))

    print("\nTotal Questions:", total)
    print("Correct Predictions:", correct)
    print("Evaluation Score:", round(accuracy, 2), "%")

    return accuracy


if __name__ == "__main__":
    evaluate_assistant()
