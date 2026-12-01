"""The errors the package raises."""


class InputError(Exception):
    """A refusal the CLI reports as `error: <message>` and exit status 2."""


class UsageError(Exception):
    """A command line or an environment this tool cannot act on."""
