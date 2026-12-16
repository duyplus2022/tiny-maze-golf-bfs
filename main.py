import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
for file in os.listdir('/input'):
    sys.stdout = open('/output/' + file[:-2] + 'out', 'w')
    for line in open('/input/' + file).read().split(' ')[1:]:
        b = int(line.split()[0]) + 1
        dist = list(-('#' < token) for token in line + '\n' * b)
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
