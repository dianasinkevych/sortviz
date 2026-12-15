import time


class Tracer:
    """
    Collects execution statistics for sorting algorithms.

    Tracks comparisons, swaps, writes, and execution time.
    Can optionally disable array state recording to reduce
    memory usage during benchmarking.

    Examples
    --------
    >>> tracer = Tracer()
    >>> tracer.add_comparison()
    >>> tracer.add_swap()
    >>> tracer.summary()

    Returns collected execution statistics.
    """

    def __init__(self, record_states=True):
        self.record_states = record_states

        self.comparisons = 0
        self.swaps = 0
        self.writes = 0

        self.start_time = None
        self.end_time = None

    def start(self):
        """
        Start execution time measurement.
        """
        self.start_time = time.perf_counter()

    def stop(self):
        """
        Stop execution time measurement.
        """
        self.end_time = time.perf_counter()

    def add_comparison(self):
        """
        Increment the comparison counter.
        """
        self.comparisons += 1

    def add_swap(self):
        """
        Increment the swap counter.
        """
        self.swaps += 1

    def add_write(self):
        """
        Increment the write counter.
        """
        self.writes += 1

    @property
    def array_writes(self):
        """
        Return the total number of array write operations.

        A swap is counted as two writes, while a direct write
        is counted as one.
        """
        return self.writes + 2 * self.swaps

    @property
    def elapsed_time(self):
        """
        Return algorithm execution time in seconds.

        Returns 0 if the timer has not been started or stopped.
        """
        if self.start_time is None or self.end_time is None:
            return 0

        return self.end_time - self.start_time

    def reset(self):
        """
        Reset all collected statistics and timing information.
        """
        self.comparisons = 0
        self.swaps = 0
        self.writes = 0

        self.start_time = None
        self.end_time = None

    def summary(self):
        """
        Return all collected metrics as a dictionary.

        Includes comparisons, swaps, writes, total array writes,
        and execution time.
        """
        return {
            "comparisons": self.comparisons,
            "swaps": self.swaps,
            "writes": self.writes,
            "array_writes": self.array_writes,
            "time": self.elapsed_time
        }

def snapshot(arr, tracer=None):
    """
    Create an array snapshot for a visualization event.

    Returns a copy of the array or None if state recording
    is disabled in the tracer.
    """
    if tracer is not None and not tracer.record_states:
        return None

    return arr.copy()