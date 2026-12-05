from prompt_toolkit import PromptSession

from shell.banner import display_banner
from shell.prompt import get_prompt

import os

from shell.parser import parse_command
from shell.dispatcher import dispatch
from shell.registry import load_builtin_commands, register_command
from shell.history import CommandHistory
from shell.context import Context
from commands.data import create_data_handler




def start_terminal():

    history = CommandHistory()
    load_builtin_commands(history)
    context = Context()
    register_command("data", create_data_handler(context))

    display_banner()
    session = PromptSession()

    while True:
        try:
            raw = session.prompt(get_prompt)
            parsed = parse_command(raw)

            if parsed is None:
                continue

            if parsed["command"] == "exit":
                break

            history.add(raw)
            dispatch(parsed)

        except KeyboardInterrupt:
            print()
        except EOFError:
            print()
            break

    print("Owlix session closed.")


if __name__ == "__main__":
    start_terminal()