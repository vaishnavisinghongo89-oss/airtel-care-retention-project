from pathlib import Path
import pandas as pd
import re

def search_knowledge_base(question, top_k=1):
    path = Path("data/kb_articles.csv")

    if not path.exists():
        return []

    articles = pd.read_csv(path).fillna("")

    stop_words = {
        "how", "can", "i", "the", "is", "my", "a",
        "to", "what", "do", "check", "please"
    }

    question_words = {
        word for word in re.findall(r"\b\w+\b", question.lower())
        if word not in stop_words
    }

    results = []

    for _, article in articles.iterrows():
        title = str(article.get("title", ""))
        content = str(article.get("content", ""))

        title_words = set(re.findall(r"\b\w+\b", title.lower()))
        content_words = set(re.findall(r"\b\w+\b", content.lower()))

        title_score = len(question_words & title_words)
        content_score = len(question_words & content_words)

        score = (title_score * 3) + content_score

        if score > 0:
            text = f"{article['article_id']} {title} {content}"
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