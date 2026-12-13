from core import Tracer


def benchmark(algorithm, data):
    """
    Runs an algorithm and returns the summary of the result\n
    algorithm: algorithm to run\n
    data: data to run\n
    """

    tracer = Tracer()

    tracer.start()

    for _ in algorithm(data, tracer):
        pass

    tracer.stop()

    return tracer.summary()


def benchmark_many(algorithms, data):
    """
    Runs multiple algorithms and returns the summary of the results\n
    algorithms: algorithms to run\n
    data: data to run
    """

    results = []

    for name, algorithm in algorithms.items():

        result = benchmark(
            algorithm,
            data
        )

        result["algorithm"] = name

        results.append(result)

    return results