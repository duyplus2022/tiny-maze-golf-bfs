import os
import re
import sys
from collections import Counter, defaultdict, deque
for name in os.listdir('/input'):
    sys.stdout = open('/output/' + name[:-2] + 'out', 'w')
    for line in re.split(r'\d+ \d+\n', open('/input/' + name).read())[1:]:
        b = line.find('\n') + 1
        dist = [-('#' < token) for token in line] + [0] * b
        start = line.find('E')
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - b, node - 1, node + b:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('S')])
