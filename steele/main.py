from agents import Runner, SQLiteSession

from steele.agent import create_agent
from steele.config import (
    get_openai_api_key,
    get_openai_model,
)


def main() -> None:
    print("Starting Agent Steele...")

    get_openai_api_key()

    agent = create_agent()
    session = SQLiteSession("steele-local")

    print(f"Model: {get_openai_model()}")
    print("Agent Steele is ready.")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ("exit", "quit"):
                break

            if not user_input:
                continue

            result = Runner.run_sync(
                agent,
                user_input,
                session=session,
                max_turns=5,
            )

            print(f"\nSteele: {result.final_output}\n")

        except (KeyboardInterrupt, EOFError):
            break

        except Exception as error:
            print(f"\nAgent error: {type(error).__name__}\n")

    print("\nAgent Steele shutting down.")


if __name__ == "__main__":
    main()