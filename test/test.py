

import unittest
import tempfile
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from shell.registry import (
    COMMAND_REGISTRY,
    load_builtin_commands,
    get_command,
    list_commands
)

from shell.history import CommandHistory


class OWLIXRegistryTests(unittest.TestCase):

    def setUp(self):
        self.original_registry = COMMAND_REGISTRY.copy()
        COMMAND_REGISTRY.clear()

        self.temp_dir = tempfile.TemporaryDirectory()

        history_file = Path(self.temp_dir.name) / "history.txt"
        self.history = CommandHistory(history_file)

        load_builtin_commands(self.history)

    def tearDown(self):
        COMMAND_REGISTRY.clear()
        COMMAND_REGISTRY.update(self.original_registry)

        self.temp_dir.cleanup()

    def test_commands_are_registered(self):

        expected_commands = [
            "cp", "mv", "rm", "mkdir", "cd",
            "touch", "ls", "tree", "cat", "less",
            "head", "tail", "nano", "cut", "uniq",
            "echo", "wc", "sort", "diff",
            "history", "chmod", "whoami", "uname",
            "owlix", "owlix config", "help"
        ]

        registered = list_commands()

        for command in expected_commands:
            with self.subTest(command=command):
                self.assertIn(command, registered)

    def test_all_registered_handlers_are_callable(self):

        for command in list_commands():
            with self.subTest(command=command):
                self.assertTrue(callable(get_command(command)))

    def test_history_handler_is_registered(self):

        handler = get_command("history")

        self.assertIsNotNone(handler)
        self.assertTrue(callable(handler))

    def test_history_add(self):

        self.history.add("ls")

        self.assertIn("ls", self.history.get_all())

    def test_history_persistence(self):

        self.history.add("pwd")

        new_history = CommandHistory(self.history.history_file)

        self.assertIn("pwd", new_history.get_all())

    def test_history_search(self):

        self.history.add("mkdir project")
        self.history.add("ls")
        self.history.add("mkdir data")

        results = self.history.search("mkdir")

        self.assertEqual(len(results), 2)

    def test_history_last_commands(self):

        self.history.add("pwd")
        self.history.add("ls")
        self.history.add("whoami")

        results = self.history.get_last(2)

        self.assertEqual(results, ["ls", "whoami"])

    def test_history_clear(self):

        self.history.add("pwd")
        self.history.clear()

        self.assertEqual(self.history.get_all(), [])
        self.assertFalse(self.history.history_file.exists())

    def test_history_command_output(self):

        handler = get_command("history")

        self.history.add("pwd")
        self.history.add("ls")

        output = StringIO()

        with redirect_stdout(output):
            handler([])

        self.assertIn("pwd", output.getvalue())
        self.assertIn("ls", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
