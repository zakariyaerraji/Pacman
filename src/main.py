import sys
from parsing import Parsing


def main():
    if len(sys.argv) != 2:
        raise ValueError("Usage: python3 pac-man.py config.json")
    parsing = Parsing(sys.argv[1])
    data = parsing.data

try:
    main()
except Exception as e:
    print(e)
