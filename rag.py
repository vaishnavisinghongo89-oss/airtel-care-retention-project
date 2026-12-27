from pathlib import Path
import pandas as pd


def search_knowledge_base(question, top_k=3):
    path = Path("data/kb_articles.csv")

    if not path.exists():
        return []

    articles = pd.read_csv(path).fillna("")
    question_words = set(question.lower().split())

    results = []

    for _, article in articles.iterrows():
        text = " ".join(str(value) for value in article.values)
        words = set(text.lower().split())
        score = len(question_words.intersection(words))

        if score > 0:
            results.append((score, text))

    results.sort(key=lambda item: item[0], reverse=True)

    return [
        {"score": score, "article": text}
        for score, text in results[:top_k]
    ]


if __name__ == "__main__":
    question = input("Enter a customer question: ")
    for result in search_knowledge_base(question):
        print(result["article"])