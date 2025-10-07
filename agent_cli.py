# agent_cli.py
# Simple conversational agent using hardcoded Q&A and optional OpenAI fallback.

import difflib
import os

# Hardcoded dataset (use exactly the JSON you were given)
DATA = [
    {
        "question": "What does the eligibility verification agent (EVA) do?",
        "answer": "EVA automates the process of verifying a patient’s eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
    },
    {
        "question": "What does the claims processing agent (CAM) do?",
        "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
    },
    {
        "question": "How does the payment posting agent (PHIL) work?",
        "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
    },
    {
        "question": "Tell me about Thoughtful AI's Agents.",
        "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
    },
    {
        "question": "What are the benefits of using Thoughtful AI's agents?",
        "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
    }
]

QUESTIONS = [item["question"] for item in DATA]


def find_hardcoded_answer(user_text):
    """Try to find the best matching hardcoded question."""
    # 1) Exact / substring match (case-insensitive)
    for q, item in zip(QUESTIONS, DATA):
        if q.lower() in user_text.lower() or user_text.lower() in q.lower():
            return item["answer"], "hardcoded (substring)"
    # 2) Fuzzy match using difflib
    best = difflib.get_close_matches(user_text, QUESTIONS, n=1, cutoff=0.5)
    if best:
        idx = QUESTIONS.index(best[0])
        return DATA[idx]["answer"], "hardcoded (fuzzy)"
    # Nothing matched
    return None, None

#  LLM fallback (OpenAI)
def llm_fallback(user_text):
    """If you want nicer fallback answers, enable OpenAI by installing openai and setting OPENAI_API_KEY."""
    try:
        import openai
    except Exception:
        return ("I don't have a matched answer. Try asking about EVA, CAM, or PHIL, "
                "or provide more details so I can help."), "offline_fallback"

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return ("I don't have a matched answer. If you'd like, set OPENAI_API_KEY in your environment "
                "to enable AI-powered fallback responses."), "no_api_key"

    openai.api_key = api_key
    try:
        # short chat completion request
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers briefly."},
                {"role": "user", "content": "User question: " + user_text}
            ],
            max_tokens=120,
            temperature=0.2
        )
        text = response["choices"][0]["message"]["content"].strip()
        return text, "llm"
    except Exception as e:
        return f"LLM error: {e}", "llm_error"

# Main interactive loop 
def main():
    print("Thoughtful AI — simple support agent (type 'exit' or 'quit' to stop)\n")
    while True:
        user = input("You: ").strip()
        if not user:
            print("Please type a question (e.g., 'What does the eligibility verification agent (EVA) do?')")
            continue
        if user.lower() in ("exit", "quit"):
            print("Agent: Goodbye — have a great day!")
            break

        answer, source = find_hardcoded_answer(user)
        if answer:
            print("\nAgent (hardcoded):", answer, "\n")
            continue

        
        fallback, fsrc = llm_fallback(user)
        print(f"\nAgent ({fsrc}): {fallback}\n")

if __name__ == "__main__":
    main()
