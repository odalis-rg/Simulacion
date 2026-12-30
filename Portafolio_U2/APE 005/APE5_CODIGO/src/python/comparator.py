class Comparator:
    def compare(self, first, second, limit=20):
        return [(i + 1, a, b) for i, (a, b) in enumerate(zip(first[:limit], second[:limit]))]

    def verify(self, first, second):
        return len(first) == len(second) and all(a == b for a, b in zip(first, second))
