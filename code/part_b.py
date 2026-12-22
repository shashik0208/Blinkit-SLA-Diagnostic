import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean_data


def make_summary(df, key):
    """Summarise order count, on-time rate and mean delivery by one grouping key."""
    orders = df.groupby(key)["on_time"].count()
    on_time_pct = df.groupby(key)["on_time"].mean() * 100
    mean_delivery_min = df.groupby(key)["delivery_min"].mean()
    table = pd.DataFrame({
        "orders": orders,
        "on_time_pct": on_time_pct,
        "mean_delivery_min": mean_delivery_min
    })
    return table.sort_values("on_time_pct", ascending=True)


def write_results(results):
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")


def main():
    df, _ = build_clean_data()

    # B.1: cluster-by-time cells. Keep cells with at least 150 orders.
    df["cell"] = df["cluster"] + " | " + df["band"]
    cell_table = make_summary(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= 150]
    cell_table.to_csv(
        "outputs/part_b_cell_table.csv",
        index_label="cell",
        float_format="%.4f"
    )

    band_table = make_summary(df, "band")
    band_table.to_csv(
        "outputs/part_b_band_table.csv",
        index_label="band",
        float_format="%.4f"
    )

    category_table = make_summary(df, "category")
    category_table.to_csv(
        "outputs/part_b_category_table.csv",
        index_label="category",
        float_format="%.4f"
    )

    cluster_table = make_summary(df, "cluster")
    cluster_table.to_csv(
        "outputs/part_b_cluster_table.csv",
        index_label="cluster",
        float_format="%.4f"
    )

    # The three lowest cells are the bottlenecks; the fourth is the comparison.
    top_cells = cell_table.head(3)
    fourth_cell = cell_table.iloc[3]
    top_cell_names = list(top_cells.index)
    lowest_band = band_table.index[0]
    lowest_category = category_table.index[0]
    lowest_cluster = cluster_table.index[0]

    # B.2 Test 1: orders outside the three bottleneck cells vs orders inside.
    in_bottlenecks = df["cell"].isin(top_cell_names)
    test1 = welch_test(
        df.loc[~in_bottlenecks, "delivery_min"],
        df.loc[in_bottlenecks, "delivery_min"]
    )

    # Test 2: Thane vs Powai.
    test2 = welch_test(
        df.loc[df["cluster"] == "Thane", "delivery_min"],
        df.loc[df["cluster"] == "Powai", "delivery_min"]
    )

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": str(top_cells.index[0]),
        "bottleneck_1_on_time_pct": float(top_cells.iloc[0]["on_time_pct"]),
        "bottleneck_2": str(top_cells.index[1]),
        "bottleneck_2_on_time_pct": float(top_cells.iloc[1]["on_time_pct"]),
        "bottleneck_3": str(top_cells.index[2]),
        "bottleneck_3_on_time_pct": float(top_cells.iloc[2]["on_time_pct"]),
        "fourth_lowest_cell": str(cell_table.index[3]),
        "fourth_lowest_on_time_pct": float(fourth_cell["on_time_pct"]),
        "lowest_band": str(lowest_band),
        "lowest_band_on_time_pct": float(band_table.iloc[0]["on_time_pct"]),
        "lowest_category": str(lowest_category),
        "lowest_category_on_time_pct": float(category_table.iloc[0]["on_time_pct"]),
        "lowest_cluster": str(lowest_cluster),
        "lowest_cluster_on_time_pct": float(cluster_table.iloc[0]["on_time_pct"]),
        "bottleneck_orders": int(top_cells["orders"].sum()),
        "test1_mean_a": float(test1[0]),
        "test1_mean_b": float(test1[1]),
        "test1_t": float(test1[2]),
        "test1_df": float(test1[3]),
        "test1_p_one_tail": float(test1[4]),
        "test1_reject_h0": "yes" if test1[4] < 0.05 else "no",
        "test2_mean_a": float(test2[0]),
        "test2_mean_b": float(test2[1]),
        "test2_t": float(test2[2]),
        "test2_df": float(test2[3]),
        "test2_p_one_tail": float(test2[4]),
        "test2_reject_h0": "yes" if test2[4] < 0.05 else "no",
    }

    write_results(results)
    print("Part B complete. Results and four tables written to outputs/.")
    print("\nThree bottleneck cells:")
    print(top_cells.to_string())
    print("\nComplete Part B results:")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")


if __name__ == "__main__":
    main()
