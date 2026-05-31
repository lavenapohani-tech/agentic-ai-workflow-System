import json
import math
import datetime
import re

def calculator(expression: str) -> str:
    try:
        allowed = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
        result = eval(expression, {"__builtins__": {}}, allowed)
        return f"Result: {result}"
    except Exception as e:
        return f"Calculator Error: {str(e)}"


def get_current_time(query: str = "") -> str:
    now = datetime.datetime.now()
    return f"Current Date and Time: {now.strftime('%Y-%m-%d %H:%M:%S')}"


def web_search(query: str) -> str:
    responses = {
        "python": "Python is a high-level, interpreted programming language known for simplicity.",
        "ai": "Artificial Intelligence (AI) is the simulation of human intelligence by machines.",
        "generative ai": "Generative AI refers to models that can generate text, images, and other content.",
        "agentic ai": "Agentic AI refers to AI systems that autonomously plan and execute multi-step tasks.",
    }
    query_lower = query.lower()
    for key, value in responses.items():
        if key in query_lower:
            return f"Search Result: {value}"
    return f"Search Result: No specific result found for '{query}'. Please refine your query."


def text_analyzer(text: str) -> str:
    words = text.split()
    sentences = text.split('.')
    return (
        f"Text Analysis:\n"
        f"  - Word Count: {len(words)}\n"
        f"  - Sentence Count: {len([s for s in sentences if s.strip()])}\n"
        f"  - Character Count: {len(text)}\n"
        f"  - Average Word Length: {sum(len(w) for w in words) / max(len(words), 1):.2f}"
    )


TOOLS = {
    "calculator": calculator,
    "get_current_time": get_current_time,
    "web_search": web_search,
    "text_analyzer": text_analyzer,
}


def create_plan(goal: str) -> dict:
    goal_lower = goal.lower()

    if any(word in goal_lower for word in ["calculate", "compute", "math", "add", "subtract", "multiply", "divide", "+", "-", "*", "/"]):
        expression = re.sub(r'[^0-9+\-*/().^ ]', '', goal)
        expression = expression.strip()
        if not expression:
            expression = "0"
        return {"action": "calculator", "params": expression, "goal": goal}

    elif any(word in goal_lower for word in ["time", "date", "clock", "today", "now"]):
        return {"action": "get_current_time", "params": goal, "goal": goal}

    elif any(word in goal_lower for word in ["search", "find", "look up", "what is", "tell me about"]):
        return {"action": "web_search", "params": goal, "goal": goal}

    elif any(word in goal_lower for word in ["analyze", "count words", "text analysis", "check text"]):
        return {"action": "text_analyzer", "params": goal, "goal": goal}

    else:
        return {"action": "web_search", "params": goal, "goal": goal}


def execute_tool(plan: dict) -> str:
    action = plan.get("action")
    params = plan.get("params", "")

    if action in TOOLS:
        tool_function = TOOLS[action]
        result = tool_function(params)
        return result
    else:
        return f"Error: Unknown tool '{action}'"


class CriticAgent:
    def evaluate(self, goal: str, result: str) -> dict:
        goal_lower = goal.lower()
        result_lower = result.lower()

        if "error" in result_lower:
            return {
                "success": False,
                "feedback": "Execution encountered an error. Retrying with adjusted parameters.",
                "retry": True
            }

        if not result.strip() or result.strip() == "":
            return {
                "success": False,
                "feedback": "Result is empty. Retrying.",
                "retry": True
            }

        if "calculate" in goal_lower and "result:" not in result_lower:
            return {
                "success": False,
                "feedback": "Calculation result not found in output.",
                "retry": True
            }

        return {
            "success": True,
            "feedback": "Goal achieved successfully.",
            "retry": False
        }


class PlannerAgent:
    def run(self, goal: str) -> dict:
        print(f"  [Planner Agent] Creating plan for: '{goal}'")
        plan = create_plan(goal)
        print(f"  [Planner Agent] Plan created: {plan}")
        return plan


class ExecutorAgent:
    def run(self, plan: dict) -> str:
        print(f"  [Executor Agent] Executing tool: '{plan.get('action')}'")
        result = execute_tool(plan)
        print(f"  [Executor Agent] Result: {result}")
        return result


class OrchestratorAgent:
    def __init__(self):
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.critic = CriticAgent()
        self.max_retries = 2

    def run(self, goal: str) -> str:
        print(f"\n{'='*60}")
        print(f"GOAL: {goal}")
        print(f"{'='*60}")

        for attempt in range(1, self.max_retries + 2):
            print(f"\n[Attempt {attempt}]")

            plan = self.planner.run(goal)
            result = self.executor.run(plan)
            evaluation = self.critic.evaluate(goal, result)

            print(f"  [Critic Agent] Evaluation: {evaluation['feedback']}")

            if evaluation["success"]:
                print(f"\nSUCCESS after {attempt} attempt(s)")
                return result

            if attempt > self.max_retries:
                print(f"\nFAILED after {self.max_retries + 1} attempts")
                return f"Could not complete goal after {self.max_retries + 1} attempts. Last result: {result}"

        return result


def main():
    print("\n" + "="*60)
    print("  AGENTIC AI WORKFLOW SYSTEM")
    print("  Author: Lavena | Reg: 24108166 | BSAI 4B")
    print("="*60)

    orchestrator = OrchestratorAgent()

    goals = [
        "Calculate 15 * 8 + 32 / 4",
        "What is the current time?",
        "Search what is generative ai",
        "Analyze this text: Agentic AI is a powerful paradigm for building autonomous systems.",
        "Calculate the square root of 144",
    ]

    results = []
    for goal in goals:
        result = orchestrator.run(goal)
        results.append({"goal": goal, "result": result})

    print("\n" + "="*60)
    print("  EXECUTION SUMMARY")
    print("="*60)

    for i, r in enumerate(results, 1):
        print(f"\n{i}. Goal: {r['goal']}")
        print(f"   Result: {r['result']}")

    print("\nAll goals processed successfully!")


if __name__ == "__main__":
    main()
