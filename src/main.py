from src.agent import get_agent

if __name__ == "__main__":
    agent = get_agent()
    while (prompt := input("Enter a prompt (q to quit): ")) != "q":
        result = agent.run(prompt)
        print(result)
