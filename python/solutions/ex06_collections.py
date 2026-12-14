"""
06 - collections, heapq and bisect

Things to know
--------------
collections
- Counter(iterable) counts items. c[missing] is 0 (no KeyError).
  c.most_common(k) -> [(item, count), ...]. Counters support +, -, &, |
  and can be compared with ==. c.update(more_items) adds counts.
- defaultdict(list) / defaultdict(int) / defaultdict(set) creates the default
  value on first access to a missing key: g[a].append(b).
- deque: O(1) append, appendleft, pop, popleft. deque(maxlen=n) keeps only the
  last n items. d.rotate(k). Use it as a queue; list.pop(0) is O(n).
- namedtuple("Point", ["x", "y"]) makes a tuple class with named fields.
  p.x, p._replace(x=5), p._asdict().
- OrderedDict has move_to_end(key) and popitem(last=False).

heapq (works on a plain list, MIN-heap)
- heapq.heapify(lst), heappush(h, x), heappop(h), h[0] is the smallest.
- For a max-heap push negated values: heappush(h, -x).
- Push tuples to sort by priority: heappush(h, (priority, name)).
- heapq.nsmallest(k, items, key=...) and nlargest(k, items, key=...).

bisect (works on a SORTED list)
- bisect_left(a, x): first index where x could go (before equal items).
- bisect_right(a, x): after equal items. insort(a, x) inserts keeping order.
"""

import heapq
from bisect import bisect_left, bisect_right, insort
from collections import Counter, OrderedDict, defaultdict, deque, namedtuple
from math import dist

# Create a namedtuple class called Point with fields x and y.
Point = namedtuple("Point", ["x", "y"])


def distance(p: "Point", q: "Point") -> float:
    """Euclidean distance between two Points. Access fields by name."""
    return dist((p.x, p.y), (q.x, q.y))


def is_anagram(a: str, b: str) -> bool:
    """True if a and b use the same letters the same number of times. Use Counter."""
    return Counter(a) == Counter(b)


def top_k_frequent(items: list, k: int) -> list:
    """Return the k most common items, most common first. Use Counter.most_common."""
    return [item for item, _ in Counter(items).most_common(k)]


def build_graph(edges: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Build an undirected adjacency list with defaultdict(list).
    Neighbors appear in the order the edges are given.

    >>> dict(build_graph([("a", "b"), ("a", "c")]))
    {'a': ['b', 'c'], 'b': ['a'], 'c': ['a']}
    """
    graph: dict[str, list[str]] = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph


def last_n(items, n: int) -> list:
    """Return the last n items of any iterable, in order, keeping at most n
    in memory. Use deque with maxlen.
    """
    return list(deque(items, maxlen=n))


class LRUCache:
    """A cache with a fixed capacity. When it's full, putting a new key evicts
    the least recently USED key. get() counts as a use.
    Use an OrderedDict (move_to_end, popitem(last=False)).
    """

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data: OrderedDict = OrderedDict()

    def get(self, key):
        """Return the value, or -1 if the key is missing."""
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value) -> None:
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


def kth_largest(nums: list[int], k: int) -> int:
    """Return the k-th largest number. Don't sort: keep a min-heap of size k
    with heappush / heappop (or heappushpop). h[0] is then the answer.
    """
    heap: list[int] = []
    for n in nums:
        if len(heap) < k:
            heapq.heappush(heap, n)
        else:
            heapq.heappushpop(heap, n)
    return heap[0]


def process_tasks(tasks: list[tuple[int, str]]) -> list[str]:
    """Tasks are (priority, name). Lower priority number runs first; equal
    priorities run in name order. Push everything on a heap, then pop until
    empty and return the names.
    """
    heap: list[tuple[int, str]] = []
    for task in tasks:
        heapq.heappush(heap, task)
    return [heapq.heappop(heap)[1] for _ in range(len(heap))]


def count_in_range(sorted_nums: list[int], lo: int, hi: int) -> int:
    """Count values v with lo <= v <= hi in a sorted list, in O(log n).
    Use bisect_left and bisect_right.
    """
    return bisect_right(sorted_nums, hi) - bisect_left(sorted_nums, lo)


def insert_sorted(sorted_nums: list[int], x: int) -> None:
    """Insert x into the sorted list IN PLACE so it stays sorted. Use insort."""
    insort(sorted_nums, x)
