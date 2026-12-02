#!/usr/bin/env python3
import sys
from collections import Counter
from functools import reduce

c = Counter([int(x.strip()) for x in open(sys.argv[1]).readlines() if x])
print(reduce(lambda acc, curr: acc * curr, [x[0] for x in c.most_common(3)]))
print(reduce(lambda acc, curr: acc * curr, [x[0] for x in c.most_common()][-3:]))