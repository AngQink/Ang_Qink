"""Implement DYADIC VEIL according to SPEC.md."""
import json
import sys


def main():
    for line in sys.stdin.buffer:
        if not line.strip():continue
        c=json.loads(line)
        if c['op']=='solve':raise NotImplementedError('Implement the exact modular solver')
        sys.stdout.buffer.write(b'{"ok":true}\n');sys.stdout.buffer.flush()


if __name__=='__main__':main()
