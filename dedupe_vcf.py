import sys
max_lines = int(sys.argv[1]) if len(sys.argv) > 1 else 100
seen = set()
emitted = 0
for raw in sys.stdin:
    line = raw.strip()
    if not line or line in seen:
        continue
    seen.add(line)
    print(line)
    emitted += 1
    if emitted >= max_lines:
        break