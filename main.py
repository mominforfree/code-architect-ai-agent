from rich import print
from agents.pm_agent import create_requirements
from agents.coder_agent import generate_code
from agents.reviewer_agent import review_code
from tools.file_tools import write_file


MAX_RETRIES = 3


def main():
    print("[bold cyan]Code Architect - Multi-Agent AI Developer[/bold cyan]")
    print("[yellow]PM Agent → Coder Agent → Reviewer Agent → Fix Loop[/yellow]\n")

    user_prompt = input("Bro, kya build karna hai? ")

    print("\n[bold blue]PM Agent requirements bana raha hai...[/bold blue]")
    requirements = create_requirements(user_prompt)

    print("\n[bold green]Requirements:[/bold green]")
    print(requirements)

    previous_code = ""
    previous_error = ""

    for attempt in range(1, MAX_RETRIES + 1):
        print(f"\n[bold yellow]Coder Agent attempt {attempt}/{MAX_RETRIES}...[/bold yellow]")

        code = generate_code(
            requirements=requirements,
            previous_code=previous_code,
            previous_error=previous_error
        )

        write_file("solution.py", code)

        print("[bold blue]Reviewer Agent code run kar raha hai...[/bold blue]")
        review = review_code("solution.py")

        if review["approved"]:
            print("\n[bold green]Success! Code run ho gaya.[/bold green]")

            if review["stdout"]:
                print("\n[bold cyan]Program Output:[/bold cyan]")
                print(review["stdout"])

            print("\n[green]Final code workspace/solution.py mein save hai.[/green]")
            break

        print("\n[bold red]Code failed.[/bold red]")
        print("[red]Error:[/red]")
        print(review["stderr"])

        previous_code = code
        previous_error = review["stderr"]

    else:
        print("\n[bold red]Max retries complete. Code abhi bhi fail ho raha hai.[/bold red]")
        print("[yellow]Last error:[/yellow]")
        print(previous_error)


if __name__ == "__main__":
    main()