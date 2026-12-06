_VALID_STYLES_MESSAGE = "Valid styles are plain, formal, and shout."


def format_greeting(name: str, style: str = "plain") -> str:
    """Format a stripped name using one of the supported greeting styles."""
    name = name.strip()
    if not name:
        raise ValueError(f"Name must not be empty. {_VALID_STYLES_MESSAGE}")

    if style == "formal":
        return f"Good day, {name}."

    plain = f"Hello, {name}!"
    if style == "plain":
        return plain
    if style == "shout":
        return plain.upper()

    raise ValueError(f"Unknown style {style!r}. {_VALID_STYLES_MESSAGE}")
