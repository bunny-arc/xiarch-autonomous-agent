import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from agent import build_agent

load_dotenv()


def run_goal(goal: str):
    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("Missing GOOGLE_API_KEY in .env file.")

    app = build_agent()
    print(f"\n[Goal] {goal}\n" + "=" * 60)

    for event in app.stream({"messages": [HumanMessage(content=goal)]}, stream_mode="values"):
        last_msg = event["messages"][-1]
        msg_type = last_msg.type

        if msg_type == "ai":
            if last_msg.tool_calls:
                for call in last_msg.tool_calls:
                    print(f"\n[Reasoning -> Action] Calling `{call['name']}` with args: {call['args']}")
            elif last_msg.content:
                print(f"\n[Final Answer]\n{last_msg.content}")
        elif msg_type == "tool":
            preview = str(last_msg.content)[:300].replace("\n", " ")
            print(f"[Observation from `{last_msg.name}`] {preview}...")


if __name__ == "__main__":
    print("Autonomous AI Agent Ready. Type 'exit' to quit.")
    while True:
        user_goal = input("\nEnter your goal: ").strip()
        if not user_goal or user_goal.lower() in {"exit", "quit"}:
            break
        run_goal(user_goal)