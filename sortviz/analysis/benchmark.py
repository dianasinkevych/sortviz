import statistics

from sortviz.core import Tracer
from sortviz.datasets import DATASETS, get_dataset

METRICS = ["comparisons", "swaps", "writes", "array_writes", "time"]


def benchmark(algorithm, data, record_states=False):
    """
    Run a single benchmark for a sorting algorithm.

    Measures execution time and collects statistics using a Tracer
    instance. The algorithm is executed on the provided dataset, and
    the resulting metrics are returned as a summary dictionary.

    record_states: store array snapshots during execution
                   (required for visualization, disabled for faster benchmarking)
    """
    tracer = Tracer(record_states=record_states)

    tracer.start()

    for _ in algorithm(data, tracer):
        pass

    tracer.stop()

    return tracer.summary()


def benchmark_many(algorithms, data, record_states=False):
    """
    Run benchmarks for multiple sorting algorithms on the same dataset.

    Each algorithm is executed independently, and the collected
    statistics are returned as a list of result dictionaries.

    algorithms: dictionary {name: sorting_function}\n
    data: input dataset for benchmarking\n
    record_states: enable or disable state recording
    """
    results = []

    for name, algorithm in algorithms.items():
        result = benchmark(algorithm, data, record_states)
        result["algorithm"] = name
        results.append(result)

    return results


def run_experiment(
    algorithms,
    sizes=(100, 200, 400, 800, 1600),
    datasets=None,
    repeats=3,
    seed=0,
    progress=None,
):
    """
    Run a complete benchmarking experiment.

    Executes all selected algorithms on datasets of different sizes,
    repeats each measurement several times, and stores median values
    for all collected metrics.

    algorithms: dictionary {name: sorting_function}\n
    sizes: input sizes to test\n
    datasets: dataset types to generate\n
    repeats: number of runs for each configuration\n
    seed: random seed for dataset generation\n
    progress: optional callback for reporting progress

    Returns a list of rows ready for analysis and reporting.
    """
    if datasets is None:
        datasets = list(DATASETS)

    rows = []

    for dataset in datasets:
        for n in sizes:
            samples = [
                get_dataset(dataset, n, seed=seed + repeat)
                for repeat in range(repeats)
            ]

            for name, algorithm in algorithms.items():
                if progress:
                    progress(f"{dataset} n={n} {name}")

                try:
                    runs = [benchmark(algorithm, data) for data in samples]
                except RecursionError:
                    row = {"algorithm": name, "dataset": dataset, "n": n}
                    row.update({metric: None for metric in METRICS})
                    rows.append(row)
                    continue

                row = {"algorithm": name, "dataset": dataset, "n": n}

                for metric in METRICS:
                    row[metric] = statistics.median(run[metric] for run in runs)

                rows.append(row)

    return rows