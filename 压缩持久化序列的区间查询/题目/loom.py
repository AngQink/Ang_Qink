"""Round 2 entry point. Replace this skeleton; read SPEC.md first."""
import json
import sys


def main():
    for line in sys.stdin.buffer:
        command = json.loads(line.decode('utf-8'))
        raise NotImplementedError(command['op'])


if __name__ == '__main__':
    main()
