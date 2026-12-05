"""Round 3 entry point. Implement the protocol in SPEC.md using standard library only."""
import json
import sys


def main():
    for line in sys.stdin.buffer:
        cmd=json.loads(line)
        raise NotImplementedError(cmd['op'])


if __name__=='__main__':
    main()
