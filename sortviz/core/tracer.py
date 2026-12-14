import time


class Tracer:
    """
    Collects statistic of algorithm runs
    """

    def __init__(self, record_states=True):
        self.record_states = record_states

        self.comparisons = 0
        self.swaps = 0
        self.writes = 0

        self.start_time = None
        self.end_time = None

    def start(self):
        self.start_time = time.perf_counter()

    def stop(self):
        self.end_time = time.perf_counter()

    def add_comparison(self):
        self.comparisons += 1

    def add_swap(self):
        self.swaps += 1

    def add_write(self):
        self.writes += 1

    @property
    def array_writes(self):
        """
        Спільна метрика для порівняння алгоритмів: усього записів у масив.
        Обмін (swap) = 2 записи, окремий запис (write) = 1.
        """
        return self.writes + 2 * self.swaps

    @property
    def elapsed_time(self):
        if self.start_time is None or self.end_time is None:
            return 0

        return self.end_time - self.start_time

    def reset(self):
        self.comparisons = 0
        self.swaps = 0
        self.writes = 0

        self.start_time = None
        self.end_time = None

    def summary(self):
        return {
            "comparisons": self.comparisons,
            "swaps": self.swaps,
            "writes": self.writes,
            "array_writes": self.array_writes,
            "time": self.elapsed_time
        }

def snapshot(arr, tracer=None):
    """
    Стан масиву для події Step: копія або None (якщо tracer вимкнув копії).
    """
    if tracer is not None and not tracer.record_states:
        return None

    return arr.copy()