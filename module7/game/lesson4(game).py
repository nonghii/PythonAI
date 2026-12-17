# ХРЕСТИКИ НУЛИКИ


def create_board() -> list[list[str]]:

    board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    return board


def show_board(board: list[list[str]]) -> None:

    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def make_move(board: list[list[str]], symbol: str) -> None:

    pass


def check_winner(board: list[list[str]]) -> str:

    pass


def check_draw(board: list[list[str]]) -> bool:

    pass


def main() -> None:

    pass
