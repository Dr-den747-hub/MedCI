import io, sys, re
from collections import Counter

path = sys.argv[1]
s = io.open(path, encoding='utf-8').read()

parts = re.split(r'<div class="month-header">(.*?)</div>', s)
for i in range(1, len(parts), 2):
    month = parts[i]
    block = parts[i + 1]
    cell_iter = list(re.finditer(r'<div class="day-cell([^"]*)"', block))
    stats = Counter()
    hours = Counter()
    shifts = 0
    for j, m in enumerate(cell_iter):
        start = m.end()
        end = cell_iter[j + 1].start() if j + 1 < len(cell_iter) else block.find('<!--', start)
        if end == -1:
            end = len(block)
        chunk = block[start:end]
        classes = m.group(1).strip()
        if 'shift-day' in classes:
            kind = 'day'
        elif 'shift-night' in classes:
            kind = 'night'
        elif 'shift-long' in classes:
            kind = 'long'
        elif 'weekend' in classes:
            kind = 'weekend'
        elif 'no-data' in classes:
            kind = 'empty'
        else:
            kind = 'other'
        stats[kind] += 1
        t = re.search(r'(\d\d):\d\d-(\d\d):\d\d', chunk)
        if t:
            hours[kind] += int(t.group(2)) - int(t.group(1))
            shifts += 1
    print(month, '| cells:', sum(stats.values()), '|', dict(stats),
          '| shifts:', shifts, '| hours:', sum(hours.values()), dict(hours))
