import statistics

from sortviz.core import Tracer
from sortviz.datasets import DATASETS, get_dataset

METRICS = ["comparisons", "swaps", "writes", "array_writes", "time"]


def benchmark(algorithm, data, record_states=False):
    tracer = Tracer(record_states=record_states)

    tracer.start()

    for _ in algorithm(data, tracer):
        pass

    tracer.stop()

    return tracer.summary()


def benchmark_many(algorithms, data, record_states=False):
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