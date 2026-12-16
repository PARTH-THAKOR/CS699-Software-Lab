#   pip install ollama       installs the Python library
#   ollama pull qwen2.5      downloads the LLM to your computer

import ollama   # library that runs the LLM locally and handles tool descriptions


# TOOL: is a normal Python function that we wrote ourselves - The LLM never runs this code. It only ASKS for it to be run.

def count_letter(word: str, letter: str) -> int:
    """Count how many times a letter appears in a word."""
    return word.lower().count(letter.lower())

messages = [{"role": "user", "content": "How many r's are in strawberry?"}]         # TASK + MEMORY:The LLM has no memory of its own (it is stateless), so this whole list is sent to it every time


# LOOP: repeat Think - Act - Observe until the task is done
# range(5) is a GUARDRAIL for the model: at most 5 rounds, so it can never run forever.

for step in range(5):

    reply = ollama.chat(model="qwen2.5", messages=messages, tools=[count_letter]).message           #LLM call
    messages.append(reply)                  # Save the model's reply in memory so it sees it next round.
    if not reply.tool_calls:
        break

    for call in reply.tool_calls:
        result = count_letter(**call.function.arguments)
        print("TOOL:", call.function.name, call.function.arguments, "->", result)

        messages.append({"role": "tool", "content": str(result), "tool_name": call.function.name})          #the tool result is saved into memory. In the next round the LLM reads it and uses it to write the answer.
print("ANSWER:", reply.content)



