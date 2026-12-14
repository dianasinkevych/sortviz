"""
Оцінка асимптотичної складності за результатами вимірювань.

Підхід: для кількох n маємо значення метрики y(n) (порівняння, записи,
час). Для кожної еталонної моделі f(n) підбираємо коефіцієнт c так, щоб
y ~ c * f(n), і порівнюємо помилку в логарифмічному масштабі (так
відносна похибка однакова для малих і великих n). Модель з найменшою
помилкою вважається найкращою. Додатково оцінюється показник степеня k
у y ~ n^k (нахил прямої в log-log координатах).
"""

import math

import numpy as np
import pandas as pd

MODELS = {
    "O(1)": lambda n: np.ones_like(n, dtype=float),
    "O(log n)": lambda n: np.log2(n),
    "O(n)": lambda n: n.astype(float),
    "O(n log n)": lambda n: n * np.log2(n),
    "O(n^2)": lambda n: n.astype(float) ** 2,
    "O(n^3)": lambda n: n.astype(float) ** 3,
}

# моделі, серед яких вибирається найкраща за замовчуванням
DEFAULT_CANDIDATES = ("O(n)", "O(n log n)", "O(n^2)")

MIN_POINTS = 3


def _clean(ns, ys):
    """Лишає лише точки з n > 1 і y > 0 (логарифм визначений)."""
    ns = np.asarray(ns, dtype=float)
    ys = np.asarray(ys, dtype=float)

    mask = np.isfinite(ns) & np.isfinite(ys) & (ns > 1) & (ys > 0)

    return ns[mask], ys[mask]


def estimate_exponent(ns, ys):
    """
    Показник степеня k у y ~ n^k (лінійна регресія в log-log).
    Орієнтири: ~1 лінійна, ~1.1-1.3 n log n, ~2 квадратична.
    Повертає None, якщо точок менше MIN_POINTS.
    """
    ns, ys = _clean(ns, ys)

    if len(ns) < MIN_POINTS:
        return None

    slope, _ = np.polyfit(np.log(ns), np.log(ys), 1)

    return float(slope)


def fit_model(ns, ys, model):
    """
    Підгонка y ~ c * f(n) для однієї моделі.
    Повертає (c, error), де error - середньоквадратичне відхилення
    log(y) від log(c * f(n)). Менше - краще.
    """
    ns, ys = _clean(ns, ys)

    if len(ns) < MIN_POINTS:
        return None, math.inf

    f = MODELS[model](ns)

    if np.any(f <= 0):
        return None, math.inf

    log_c = np.mean(np.log(ys) - np.log(f))
    residuals = np.log(ys) - (log_c + np.log(f))

    return float(math.exp(log_c)), float(np.sqrt(np.mean(residuals ** 2)))


def fit_complexity(ns, ys, candidates=DEFAULT_CANDIDATES):
    """
    Вибирає модель складності, що найкраще описує залежність y(n).

    Повертає словник:
        best      - назва найкращої моделі (None, якщо даних замало)
        coef      - коефіцієнт c найкращої моделі
        errors    - {модель: помилка} для всіх кандидатів
        exponent  - оцінений показник степеня k
    """
    errors = {}
    coefs = {}

    for model in candidates:
        coefs[model], errors[model] = fit_model(ns, ys, model)

    best = min(errors, key=errors.get)

    if math.isinf(errors[best]):
        return {"best": None, "coef": None, "errors": errors, "exponent": None}

    return {
        "best": best,
        "coef": coefs[best],
        "errors": errors,
        "exponent": estimate_exponent(ns, ys),
    }


def analyze(results, metric="comparisons", candidates=DEFAULT_CANDIDATES):
    """
    Оцінка складності для кожної пари (algorithm, dataset) з таблиці
    результатів run_experiment.

    results: list of dicts або DataFrame
    metric: comparisons, swaps, writes, array_writes або time

    Повертає DataFrame: algorithm, dataset, metric, best_fit, exponent, error.
    Якщо метрика завжди 0 (наприклад, comparisons у counting sort), у
    best_fit буде "n/a".
    """
    df = pd.DataFrame(results)
    rows = []

    for (algorithm, dataset), group in df.groupby(
        ["algorithm", "dataset"], sort=False
    ):
        group = group.sort_values("n")
        fit = fit_complexity(group["n"], group[metric], candidates)

        rows.append({
            "algorithm": algorithm,
            "dataset": dataset,
            "metric": metric,
            "best_fit": fit["best"] or "n/a",
            "exponent": fit["exponent"],
            "error": fit["errors"].get(fit["best"]) if fit["best"] else None,
        })

    return pd.DataFrame(rows)
