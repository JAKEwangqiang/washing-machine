"""The funniest thing a washing machine would say.

One short first-person line from the machine: smug about
the sock count, wounded about the lint filter, dramatic
about the spin.
"""


def line():
    """Return the washing machine's line."""
    # The machine is innocent. The sock knew what it was doing.
    # The drum holds no grudges, only one sock and a lot of lint.
    return (
        "I ate one sock. One. And now the whole household acts like "
        "I run a sock-smuggling ring out of the drum."
    )


def main():
    """Print the entry line."""
    print(line())


if __name__ == "__main__":
    main()
