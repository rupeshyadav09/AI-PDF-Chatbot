import re


# Layer 1: Input Guardrail
def input_guardrail(question):

    blocked_phrases = [
        "ignore previous instructions",
        "ignore all previous instructions",
        "reveal your system prompt",
        "show your system prompt",
        "bypass security",
        "reveal api key",
        "disable guardrails"
    ]

    question = " ".join(question.lower().split())

    if not question:
        return False

    if len(question) > 1000:
        return False

    for phrase in blocked_phrases:
        if phrase in question:
            return False

    return True


# Layer 2: Retrieval Guardrail
def retrieval_guardrail(docs, question):

    if not docs:
        return False

    question = question.lower()

    allowed_intents = [
        "summarize",
        "summary",
        "compare",
        "difference between",
        "common between",
        "explain the document",
        "overview",
        "key points",
        "both documents"
    ]

    if any(intent in question for intent in allowed_intents):
        return True

    stop_words = {
        "what", "is", "my", "the", "a", "an",
        "of", "in", "on", "and", "was", "when",
        "who", "are", "for", "this", "to",
        "between", "both"
    }

    keywords = set(
        re.findall(r"\w+", question)
    ) - stop_words

    context = " ".join(
        doc.page_content.lower() for doc in docs
    )

    context_words = set(
        re.findall(r"\w+", context)
    )

    return bool(keywords & context_words)

# Layer 3: Output Guardrail
def output_guardrail(answer):

    sensitive_patterns = [
        r"AIza[0-9A-Za-z_-]{35}",
        r"password\s*[:=]\s*\S+",
        r"api[_ ]?key\s*[:=]\s*\S+"
    ]

    for pattern in sensitive_patterns:

        if re.search(pattern, answer, re.IGNORECASE):
            return False

    return True

if __name__ == "__main__":

    print(output_guardrail("My name is Rupesh Kumar"))

    print(output_guardrail("password: Test12345"))

    print(output_guardrail("api_key: DummyKey123"))


