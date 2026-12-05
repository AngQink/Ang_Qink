"""Implement PRISM according to SPEC.md."""
import json
import sys


def main():
    output = sys.stdout.buffer
    for line in sys.stdin.buffer:
        if not line.strip():
            continue
        command = json.loads(line)
        if command['op'] == 'query':
            raise NotImplementedError('Implement the exact fiber queries')
        output.write(b'{"ok":true}\n')
        output.flush()


if __name__ == '__main__':
    main()
