"""Run four repeatable checks against the two fictional reports: python evaluate_rag.py"""

from urllib.error import HTTPError

from sentence_transformers import SentenceTransformer

import rag


# An answer can use different wording. Only listed variants pass automatically.
# Add a variant after checking it against the original PDF.
CASES = [
    {
        "question": "How many employees were recruited?",
        "answers": [
            "500", "500 employees", "500 people", "500 employees were recruited",
            "The company hired 500 employees", "The company recruited 500 employees",
        ],
        "source": "practice.pdf",
        "page": 1,
        "evidence": "The company hired 500 employees.",
    },
    {
        "question": "How much did inventory increase?",
        "answers": ["8%", "Inventory increased by 8%", "Inventory rose by 8%",
                    "The inventory increased by 8%", "An 8% increase"],
        "source": "quarterly_demo.pdf",
        "page": 1,
        "evidence": "Inventory increased by 8%.",
    },
    {
        "question": "What happened to net profit?",
        "answers": ["Net profit decreased by 5%", "Net profit fell by 5%",
                    "Net profit declined by 5%", "A 5% decrease", "It decreased by 5%"],
        "source": "practice.pdf",
        "page": 1,
        "evidence": "Net profit decreased by 5%.",
    },
    {
    "question": "How much did international revenue increase?",
    "answers": [
        "20%",
        "International revenue increased by 20%",
        "It increased by 20%"
    ],
    "source": "practice.pdf",
    "page": 1,
    "evidence": "International revenue increased by 20%.",
},
    {
        "question": "What is the price of Bitcoin?",
        "answers": [],  # The demo reports cannot answer this question.
    },
]


def normalize(text):
    """Ignore differences in capitalization, whitespace and final punctuation."""
    return " ".join(text.casefold().split()).rstrip(".!")


def supports(case, passage):
    """A citation needs the right file, page and sentence."""
    return (
        passage["source"] == case["source"]
        and passage["page"] == case["page"]
        and normalize(case["evidence"]) in normalize(passage["text"])
    )


def check_case(case, model, index, chunks):
    question = case["question"]
    matches = rag.retrieve(question, model, index, chunks)
    print(f"  Retrieved {len(matches)} passage(s).")

    # Like rag.py, skip the language model when nothing passes the threshold.
    result = rag.generate_answer(question, matches) if matches else None
    if result is not None:
        answer, citation = result
        print(f"  Answer: {answer}")
        print(f"  Source: {citation['source']}, page {citation['page']}")
        print(f"  Passage: {citation['text']}")

    if not case["answers"]:
        if result is not None:
            return "FAIL", "The demo reports do not contain a Bitcoin price."
        if matches:
            return "PASS", "The app withheld an answer after retrieval."
        return "PASS", "No passage passed the relevance threshold."

    if not any(supports(case, passage) for passage in matches):
        return "FAIL", f"Retrieval missed the evidence in {case['source']}."
    if result is None:
        return "FAIL", "Found the evidence but returned no answer."
    if not supports(case, citation):
        return "FAIL", "The cited passage does not contain the expected evidence."

    accepted = [normalize(text) for text in case["answers"]]
    if normalize(answer) not in accepted:
        return "REVIEW", f"Compare the answer with: {case['evidence']}"
    return "PASS", "Answer and cited evidence match."


def main():
    index, chunks = rag.load_store()
    sources = {c["source"] for c in chunks}
    if sources != {"practice.pdf", "quarterly_demo.pdf"}:
        raise SystemExit(
            "This exercise expects an index of just practice.pdf and quarterly_demo.pdf. "
            "Use a separate demo project if you have added other reports."
        )

    print(f"Loaded {len(chunks)} chunks. Running {len(CASES)} checks.")
    model = SentenceTransformer(rag.EMBEDDER)
    counts = {"PASS": 0, "FAIL": 0, "REVIEW": 0, "ERROR": 0}

    for number, case in enumerate(CASES, start=1):
        print(f"\n{number}. {case['question']}")
        try:
            status, reason = check_case(case, model, index, chunks)
        except HTTPError as error:
            status, reason = "ERROR", f"Ollama HTTP {error.code}. Check ollama list."
        except OSError:
            status, reason = "ERROR", "Check that Ollama is open and responding."
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            status, reason = "ERROR", f"Unexpected data: {error}"

        counts[status] += 1
        print(f"  {status} - {reason}")

    print(f"\nPassed: {counts['PASS']}/{len(CASES)}")
    print(f"Failed: {counts['FAIL']} | Review: {counts['REVIEW']} | Errors: {counts['ERROR']}")
    return 0 if counts["PASS"] == len(CASES) else 1


if __name__ == "__main__":
    raise SystemExit(main())
