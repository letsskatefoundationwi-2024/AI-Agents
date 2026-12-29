"""
My first agent: a small countdown helper.

An agent is a loop:
    1. Send the conversation to Claude, with a list of tools it may use.
    2. If Claude asks for a tool, run it and send back the result.
    3. Repeat until Claude has what it needs and writes an answer.

Run it with:   python 01_first_agent.py
Or ask your own question:   python 01_first_agent.py "How long until May 1?"
"""

import os
import sys
from datetime import date

import anthropic

MODEL = "claude-opus-5-6"
MAX_TURNS = 10  # A safety limit, so a mistake can't keep the loop (and the bill) running.
DEFAULT_QUESTION = "Which is sooner, Halloween or New Year's Day, and how many days away is each?"


# --- THE TOOL ---------------------------------------------------------------
# A tool is an ordinary Python function. Claude cannot see a calendar, so
# without this it could only guess today's date.

def days_until(month, day):
    """Count the days from today to the next time this month and day comes up."""
    today = date.today()
    # Look a few years ahead because February 29 only exists in leap years.
    for year in range(today.year, today.year + 9):
        try:
            target = date(year, month, day)
        except ValueError:
            continue  # This date doesn't exist in this year. Try the next one.
        if target >= today:
            return f"Today is {today}. The next one is {target}, {(target - today).days} days away."
    raise ValueError(f"month {month}, day {day} is not a real date")


# Claude never sees the function above. It sees only this description, and
# uses it to decide when to call the tool and what to put in.
TOOLS = [
    {
        "name": "days_until",
        "description": "Get today's date and the number of days until the next "
        "time a given month and day comes around.",
        "input_schema": {
            "type": "object",
            "properties": {
                "month": {"type": "integer", "description": "Month number, 1 to 12"},
                "day": {"type": "integer", "description": "Day of the month, 1 to 31"},
            },
            "required": ["month", "day"],
        },
    }
]


def run_tool(request):
    """Run one tool that Claude asked for, and package the result to send back."""
    print(f"  Claude asked for: {request.name} {request.input}")
    try:
        if request.name != "days_until":
            raise ValueError(f"there is no tool called {request.name}")
        result, failed = days_until(**request.input), False
    except (TypeError, ValueError, OverflowError) as error:
        # Tell Claude what went wrong instead of crashing. It can often fix it.
        result, failed = f"Error: {error}", True
    print(f"  The tool answered: {result}")
    return {
        "type": "tool_result",
        "tool_use_id": request.id,  # Matches this answer to Claude's request.
        "content": result,
        "is_error": failed,
    }


# --- THE LOOP ---------------------------------------------------------------

def run_agent(client, question):
    # Claude has no memory between requests, so we keep the whole conversation
    # in this list and send all of it every time.
    messages = [{"role": "user", "content": question}]

    for turn in range(1, MAX_TURNS + 1):
        print(f"Turn {turn}: asking Claude...")

        # Step 1: send the conversation and the list of tools.
        response = client.messages.create(
            model=MODEL,
            max_tokens=16000,  # The longest reply we allow, in tokens (pieces of words).
            tools=TOOLS,
            messages=messages,
        )

        # Step 3: Claude is finished, so return the text of its answer.
        if response.stop_reason == "end_turn":
            return "".join(block.text for block in response.content if block.type == "text")

        # Anything else except a tool request means the reply was cut short.
        if response.stop_reason != "tool_use":
            raise RuntimeError(f"Claude stopped early: {response.stop_reason}")

        # Step 2: add Claude's request to the conversation, run every tool it
        # asked for, add the results, and go around the loop again.
        messages.append({"role": "assistant", "content": response.content})
        results = [run_tool(block) for block in response.content if block.type == "tool_use"]
        messages.append({"role": "user", "content": results})

    raise RuntimeError(f"No answer after {MAX_TURNS} turns, so the agent stopped.")


# --- START HERE -------------------------------------------------------------

def main():
    # The key is a password. It comes from your computer's environment and is
    # never written in this file, because this file is public on GitHub.
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is not set. See step 4 in README.md.")

    question = " ".join(sys.argv[1:]) or DEFAULT_QUESTION
    print(f"You: {question}\n")

    try:
        # Anthropic() finds ANTHROPIC_API_KEY by itself.
        answer = run_agent(anthropic.Anthropic(), question)
    except anthropic.AuthenticationError:
        sys.exit("The API key was not accepted. Check that you copied all of it.")
    except anthropic.APIConnectionError:
        sys.exit("Could not reach Claude. Check your internet connection.")
    except anthropic.APIStatusError as error:
        sys.exit(f"Claude returned an error: {error.message}")
    except RuntimeError as error:
        sys.exit(str(error))

    print(f"\nClaude: {answer}")


if __name__ == "__main__":
    main()
