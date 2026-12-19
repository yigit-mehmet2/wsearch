import shutil
import sys
import termios
import tty


class Colors:
    # Sıfırlama ve stiller
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    REVERSE = "\033[7m"
    STRIKE = "\033[9m"

    # Standart yazı renkleri (foreground)
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Parlak yazı renkleri (bright foreground)
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Arka plan renkleri (background)
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    # İmleç ve satır kontrolü
    CURSOR_HIDE = "\033[?25l"
    CURSOR_SHOW = "\033[?25h"
    CLEAR_LINE = "\033[2K\r"
    CLEAR_TO_END = "\033[K"

    @staticmethod
    def move_up(lines: int = 1) -> str:
        return f"\033[{lines}A"

    @staticmethod
    def colorize(text: str, *codes: str) -> str:
        prefix = "".join(codes)
        return f"{prefix}{text}{Colors.RESET}"


def clear_lines(line_count: int) -> None:
    if line_count <= 0:
        return
    sys.stdout.write(f"\x1b[{line_count}A\r")
    for i in range(line_count):
        sys.stdout.write("\x1b[2K\r")
        if i < line_count - 1:
            sys.stdout.write("\x1b[1B")
    if line_count > 1:
        sys.stdout.write(f"\x1b[{line_count - 1}A")
    sys.stdout.write("\r")
    sys.stdout.flush()

def _format_line(text: str, max_width: int) -> str:
    clean = " ".join(text.splitlines()).strip()
    if max_width <= 3:
        return clean[:max_width]
    if len(clean) > max_width:
        return clean[: max_width - 3] + "..."
    return clean


def read_key():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
        if ch == "\x1b":
            seq = sys.stdin.read(2)
            if seq == "[A":
                return "UP"
            if seq == "[B":
                return "DOWN"
        return ch
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def select_option(options, prompt="Seçim yap:", highlight=Colors.CYAN):
    if not options:
        return None
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        return options[0]

    idx = 0
    total_lines = len(options) + 1

    def render(first_draw=False):
        cols = shutil.get_terminal_size(fallback=(80, 24)).columns
        content_width = max(10, cols - 3)
        prompt_line = _format_line(prompt, max(10, cols - 1))

        if not first_draw:
            sys.stdout.write(f"{Colors.move_up(total_lines)}\r")
            sys.stdout.write(f"{prompt_line}{Colors.CLEAR_TO_END}\n")
        else:
            sys.stdout.write(f"{prompt_line}\n")

        for i, opt in enumerate(options):
            fitted = _format_line(opt, content_width)
            if i == idx:
                prefix = f"{Colors.RED}>{Colors.RESET}"
                line = f"{highlight}{fitted}{Colors.RESET}"
            else:
                prefix = " "
                line = f"{Colors.RESET}{fitted}{Colors.RESET}"

            suffix = f"{Colors.CLEAR_TO_END}\n" if not first_draw else "\n"
            sys.stdout.write(f"{prefix} {line}{suffix}")
        sys.stdout.flush()

    sys.stdout.write(Colors.CURSOR_HIDE)
    sys.stdout.flush()
    try:
        render(first_draw=True)

        while True:
            key = read_key()
            if key == "UP":
                idx = (idx - 1) % len(options)
            elif key == "DOWN":
                idx = (idx + 1) % len(options)
            elif key in ("\r", "\n"):
                clear_lines(total_lines)
                return options[idx]
            elif key == "\x03":
                raise KeyboardInterrupt

            render(first_draw=False)
    finally:
        sys.stdout.write(Colors.CURSOR_SHOW)
        sys.stdout.flush()
