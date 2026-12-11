# agent.py
from llm_answer import ask_rag

def agent_ask(q):
    if "claim" in q.lower() or "deny" in q.lower():
        print("-> Agent chose Tool: Claim Checker")
    else:
        print("-> Agent chose Tool: Patient History Search")
    return ask_rag(q)

if __name__ == "__main__":
    print(agent_ask("who has sugar"))
    print(agent_ask("why claim denied?"))