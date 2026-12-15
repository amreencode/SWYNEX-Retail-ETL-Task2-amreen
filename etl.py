
import pandas as pd
import json
import os

def load_input(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input file not found: {path}")
    return pd.read_csv(path)

def run_incremental_etl(input_file, output_file, state_file):
    data = load_input(input_file)

    data["updated_at"] = pd.to_datetime(
        data["updated_at"], utc=True
    )

    if (data["amount"] < 0).any():
        raise ValueError("Amount must be non-negative")

    if os.path.exists(state_file):
        with open(state_file, "r") as file:
            state = json.load(file)
        watermark = pd.to_datetime(state["watermark"], utc=True)

        delta = data[data["updated_at"] > watermark].copy()

        if os.path.exists(output_file):
            orders = pd.read_csv(output_file)
            orders["updated_at"] = pd.to_datetime(
                orders["updated_at"], utc=True
            )
        else:
            orders = pd.DataFrame(columns=data.columns)

    else:
        delta = data.copy()
        orders = pd.DataFrame(columns=data.columns)

    if not delta.empty:
        orders = orders[
            ~orders["order_id"].isin(delta["order_id"])
        ]
        orders = pd.concat([orders, delta], ignore_index=True)
        orders = orders.sort_values("order_id").reset_index(drop=True)

        orders.to_csv(output_file, index=False)

        new_watermark = delta["updated_at"].max()

        with open(state_file, "w") as file:
            json.dump(
                {"watermark": new_watermark.isoformat()},
                file,
                indent=4
            )

    return orders
