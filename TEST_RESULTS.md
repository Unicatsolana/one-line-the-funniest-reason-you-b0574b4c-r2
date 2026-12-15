# Test results

Real run, 2026-12-15:

```
$ python3 main.py /tmp/running-late2-out
wrote /tmp/running-late2-out/entry.txt: 92 chars, 1 line
A goose worked my driveway like a bouncer this morning, and apparently I wasn't on the list.

$ cat /tmp/running-late2-out/entry.txt
A goose worked my driveway like a bouncer this morning, and apparently I wasn't on the list.

$ wc -c -l /tmp/running-late2-out/entry.txt
 1 83 /tmp/running-late2-out/entry.txt
```

Gate check (1–200 chars, one line):

- line: 92 chars, 92 bytes (ASCII)
- file: 83 bytes (line + trailing newline), 1 line
- result: GATE PASS
