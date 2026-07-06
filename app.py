from agents import agent

print("\nResearch Assistant Agent")
print("Type 'exit' to quit.\n")

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        }
    )

    print("\nFINAL ANSWER:\n")

    print(response["messages"][-1].content)

    print("\n" + "=" * 50 + "\n")

