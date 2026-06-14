from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Input, RichLog
from textual.worker import work

from agent import run_agent


class ResearchAgentUI(App):

    BINDINGS = [
        ("ctrl+l", "clear_display", "Clear Display"),
        ("ctrl+k", "clear_history", "Clear History"),
        ("ctrl+q", "quit", "Quit"),
    ]

    def __init__(self):
        super().__init__()
        self.history = []

    def compose(self) -> ComposeResult:

        yield Header()

        self.chat_log = RichLog(
            wrap=True,
            highlight=True
        )
        yield self.chat_log

        self.input_box = Input(
            placeholder="Ask a research question..."
        )
        yield self.input_box

        yield Footer()

    def on_input_submitted(self, event: Input.Submitted):

        question = event.value.strip()

        if not question:
            return

        self.chat_log.write(
            f"[bold green]You:[/bold green] {question}"
        )

        self.history.append(
            {
                "role": "user",
                "content": question
            }
        )

        self.input_box.value = ""

        self._get_response(question)

    @work(thread=True)
    def _get_response(self, question):

        try:

            answer = run_agent(question)

            self.call_from_thread(
                self.chat_log.write,
                f"[bold cyan]Agent:[/bold cyan] {answer}"
            )

            self.history.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        except Exception as e:

            self.call_from_thread(
                self.chat_log.write,
                f"[bold red]Error:[/bold red] {e}"
            )

    def action_clear_display(self):

        self.chat_log.clear()

    def action_clear_history(self):

        self.history.clear()

        self.chat_log.clear()

        self.chat_log.write(
            "[yellow]History cleared.[/yellow]"
        )

    def action_quit(self):

        self.exit()


if __name__ == "__main__":
    ResearchAgentUI().run()