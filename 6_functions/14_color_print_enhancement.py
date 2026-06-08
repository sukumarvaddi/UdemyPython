import colorama;

# Some ANSI escape sequences for colours and effects
BLACK = '\u001b[30m'
RED = '\u001b[31m'
GREEN = '\u001b[32m'
YELLOW = '\u001b[33m'
BLUE = '\u001b[34m'
MAGENTA = '\u001b[35m'
CYAN = '\u001b[36m'
WHITE = '\u001b[37m'
RESET = '\u001b[0m'

BOLD = '\u001b[1m'
UNDERLINE = '\u001b[4m'
REVERSE = '\u001b[7m'

colorama.init();


def color_print(text: str, *effects: tuple[str]) -> None:
    effects_string = "".join(effects);
    output_string = f"{effects_string} {text} {RESET}";
    print(output_string)

color_print("Hello World!", RED)
color_print("Hello World!", RED, REVERSE, UNDERLINE)
color_print("Hello World!", YELLOW)
color_print("Hello World!", RESET)



def color_print_with_args_kwargs(*args, **kwargs):
    effects_string = "".join(args);
    output_string = f"{effects_string} {kwargs.get("text", "")} {RESET}";
    print(output_string)

colorama.deinit();

color_print_with_args_kwargs(RED, UNDERLINE, REVERSE, text="Sunny")