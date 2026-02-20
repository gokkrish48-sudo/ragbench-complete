
import random
import pandas as pd

def simulate_benchmark():
    strategies = ["BM25", "Dense", "Hybrid", "Hybrid+Rerank"]
    results = []

    for s in strategies:
        precision = round(random.uniform(0.6, 0.9), 3)
        ndcg = round(random.uniform(0.65, 0.92), 3)
        latency = random.randint(10, 60)
        cost = round(random.uniform(0.0001, 0.003), 5)

        results.append({
            "Strategy": s,
            "Precision@5": precision,
            "NDCG@10": ndcg,
            "p99 Latency (ms)": latency,
            "Cost per Query ($)": cost
        })

    df = pd.DataFrame(results)
    print(df)
    return df

if __name__ == "__main__":
    simulate_benchmark()
