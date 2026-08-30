import sys
from pathlib import Path

from colorama import Fore, Style, init

init()


def print_directory_tree(directory: Path, prefix: str = "") -> None:
    entries = directory.iterdir()

    for entry in entries:
        if entry.is_dir():
            print(
                f"{prefix}  "
                f"{Fore.BLUE}{entry.name}{Style.RESET_ALL}"
            )

            child_prefix = prefix + "  "
            print_directory_tree(entry, child_prefix)

        else:
            print(
                f"{prefix}  "
                f"{Fore.GREEN}{entry.name}{Style.RESET_ALL}"
            )


def main() -> int:
    if len(sys.argv) != 2:
        print(
            f"{Fore.RED}Error: provide more details"
            f"{Style.RESET_ALL}",
            file=sys.stderr
        )
        return

    directory_path = Path(sys.argv[1]).expanduser()

    if not directory_path.exists():
        print(
            f"{Fore.RED}Error: the path does not exist: "
            f"{directory_path}{Style.RESET_ALL}",
            file=sys.stderr
        )
        return

    if not directory_path.is_dir():
        print(
            f"{Fore.RED}Error: the path does not lead to a directory: "
            f"{directory_path}{Style.RESET_ALL}",
            file=sys.stderr
        )
        return

    print(f"{Fore.YELLOW}{directory_path.name}{Style.RESET_ALL}")

    print_directory_tree(directory_path)

    return

if __name__ == "__main__":
    main()