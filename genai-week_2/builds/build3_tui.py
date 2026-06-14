from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Input, RichLog


class ChatBotApp(App):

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
            placeholder="Type a message and press Enter..."
        )
        yield self.input_box

        yield Footer()

    def on_input_submitted(self, event: Input.Submitted):

        user_message = event.value.strip()

        if not user_message:
            return

        self.history.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        self.chat_log.write(
            f"[bold green]You:[/bold green] {user_message}"
        )

        # Temporary response
        bot_response = f"Echo: {user_message}"

        self.history.append(
            {
                "role": "assistant",
                "content": bot_response
            }
        )

        self.chat_log.write(
            f"[bold cyan]Bot:[/bold cyan] {bot_response}"
        )

        self.input_box.value = ""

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
    ChatBotApp().run()