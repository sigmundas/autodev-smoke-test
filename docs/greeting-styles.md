# Greeting styles

`greetings.py` exposes `format_greeting(name: str, style: str = "plain") -> str`.
The function strips leading and trailing whitespace from `name` with `str.strip()`.
It preserves internal whitespace. Style names are case-sensitive and must match
one of the three values below exactly.

| Style | Format | Output for `name="Ada"` |
| --- | --- | --- |
| `plain` | `Hello, {name}!`, matching `app.greeting` for the stripped name. | `Hello, Ada!` |
| `formal` | `Good day, {name}.` | `Good day, Ada.` |
| `shout` | The plain greeting converted to uppercase with `str.upper()`. | `HELLO, ADA!` |

The function validates the stripped name first. If it is empty, the function
raises `ValueError` with the message
`Name must not be empty. Valid styles are plain, formal, and shout.`

If the style is unknown, the function raises `ValueError` with the message
`Unknown style {style!r}. Valid styles are plain, formal, and shout.`, where
`{style!r}` is the Python representation of the supplied style.
