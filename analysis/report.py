import pandas as pd

def save_csv(results,
             filename="results.csv"):

    df = pd.DataFrame(results)

    df.to_csv(
        filename,
        index=False
    )