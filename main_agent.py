from google import genai

tasks = []

def main_agent(user_input):
    try:
        client = genai.Client(api_key="AIzaSyCSr0JHG4jltRAP2zwcw1Y5eWSoo5MfC2I")

        prompt = f"""
You are an AI assistant.

Rules:
- If user says "add task <something>" → respond ONLY with the task
- If user asks "show tasks" → respond with "SHOW_TASKS"

User input: {user_input}
"""

        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )

        result = response.text.strip()

        # Handle task addition
        if "add task" in user_input.lower():
            task = user_input.lower().replace("add task", "").strip()
            tasks.append(task)
            return f"✅ Task added: {task}"

        # Handle show tasks
        if "show tasks" in user_input.lower():
            if not tasks:
                return "📭 No tasks yet"
            return "📋 Tasks:\n" + "\n".join(tasks)

        return result

    except Exception:
        if "add task" in user_input.lower():
            task = user_input.lower().replace("add task", "").strip()
            tasks.append(task)
            return f"✅ Task added: {task}"

        if "show tasks" in user_input.lower():
            if not tasks:
                return "📭 No tasks yet"
            return "📋 Tasks:\n" + "\n".join(tasks)

        return "🤖 Please try again."