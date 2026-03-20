import re
from transformers import pipeline
from prompt import REACT_PROMPT
from calculator import evaluate_code


# Load LLM
llm = pipeline(
    "text-generation",
    model="google/flan-t5-small",
    max_new_tokens=200
)


def call_llm(prompt):
    return llm(prompt)[0]['generated_text']


def react_loop(question):
    prompt = REACT_PROMPT.format(question=question)

    while True:

        response = call_llm(prompt)
        print(response)

        action_match = re.search(r"Action: (.*)", response)

        if action_match:
            code = action_match.group(1).strip()

            result = evaluate_code(code)

            prompt += f"\nObservation: {result}"

        if "Final Answer:" in response:
            break

    return response


question = "A rectangle has length 8 and width 5. What is its area?"

print(react_loop(question))