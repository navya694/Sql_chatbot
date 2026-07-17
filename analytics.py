import pandas as pd

def export_csv(columns, result):

    # Handle empty or invalid result
    if not result or isinstance(result, str):
        return

    try:
        df = pd.DataFrame(result, columns=columns)
        df.to_csv("query_history.csv", mode='a', index=False)
    except Exception as e:
        print("CSV Export Error:", e)