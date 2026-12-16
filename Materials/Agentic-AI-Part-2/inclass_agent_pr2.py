import ollama

# TOOLS: two normal Python functions 
def count_letter(word: str, letter: str) -> int:
    """Count how many times a letter appears in a word."""
    return word.lower().count(letter.lower())

def multiply(a: int, b: int) -> int:
    """Multiply two whole numbers."""
    return a * b


# TOOLBOX: maps the name the model asks for to the real Python function
tools = {"count_letter": count_letter, "multiply": multiply}


# TASK + MEMORY: The second part of the question needs the answer to the first part, so the agent must loop: count first, then multiply.
messages = [    {"role": "system", "content": "Use the tools for all counting and maths. One step at a time."},
                {"role": "user", "content": "Count the r's in 'strawberry', then multiply that number by 7."},      ]


# LOOP (guardrail: at most 5 rounds)
for step in range(5):
    print(f"\nLOOP {step + 1}")
    reply = ollama.chat(model="qwen2.5", messages=messages, tools=list(tools.values())).message             # LLM: send the conversation and the tool list, get the model's reply

    if reply.tool_calls:                                     # GUARDRAIL: only one tool per round, because tool 2 depends on tool 1's result
        reply.tool_calls = reply.tool_calls[:1]
    messages.append(reply)

    if not reply.tool_calls:
        print("Model asked for no tool/function anymore")
        break

    for call in reply.tool_calls:
        name = call.function.name
        args = call.function.arguments
        print(f"1. MODEL call function : run {name} with {args}")

        result = tools[name](**args)
        print(f"2. Function return : {name}({args}) = {result}")

        messages.append({"role": "tool", "content": str(result), "tool_name": name})
        print(f"3. return_append : {result} added to messages (list) for the next round, because the model has no memory")

print("\nModel Output:", reply.content)