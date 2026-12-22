import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, ols_report
from part_a import build_clean_data


def predict_order(row, coefficients):
    """Predict delivery minutes using the final model coefficients."""
    return (
        coefficients["intercept"]
        + coefficients["items"] * row["items"]
        + coefficients["distance_km"] * row["distance_km"]
        + coefficients["evening_peak"] * row["evening_peak"]
        + coefficients["fruits_veg"] * row["fruits_veg"]
    )


def main():
    df, part_a_results = build_clean_data()

    predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
        "riders_per_open_order",
    ]

    # C.1.1: inspect correlations among all five candidate predictors.
    correlations = df[predictors].corr()
    corr_riders_evening_peak = float(
        correlations.loc["riders_per_open_order", "evening_peak"]
    )
    corr_items_distance = float(
        correlations.loc["items", "distance_km"]
    )

    # C.1.2: full model with all five candidate predictors.
    full_table, full_r2, _ = ols_report(
        df[predictors],
        df["delivery_min"]
    )

    # C.1.3: final model excludes riders_per_open_order.
    final_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
    ]
    final_table, model_r2, model_n = ols_report(
        df[final_predictors],
        df["delivery_min"]
    )

    # Regression CSV: exact required header and row order.
    regression_csv = final_table.reset_index()
    regression_csv.columns = ["term", "coef", "std_err", "t", "p_value"]
    regression_csv.to_csv(
        "outputs/part_c_regression.csv",
        index=False,
        float_format="%.4f"
    )

    coefficients = final_table["coef"].to_dict()

    # C.2: size the three candidate fixes using the pinned formulas.
    evening_peak_orders = int(df["evening_peak"].sum())
    fruits_veg_orders = int(df["fruits_veg"].sum())

    fixes = {
        "evening_peak_capacity":
            float(coefficients["evening_peak"] * evening_peak_orders),
        "fruits_veg_picking":
            float(coefficients["fruits_veg"] * fruits_veg_orders),
        "shorter_radius_0_5km":
            float(coefficients["distance_km"] * 0.5 * model_n),
    }

    # Largest estimated minutes saved first.
    ranked_fixes = sorted(fixes.items(), key=lambda item: item[1], reverse=True)

    # C.2: predict every clean order and calculate residual = actual - predicted.
    df["prediction"] = df.apply(
        lambda row: predict_order(row, coefficients),
        axis=1
    )
    df["residual"] = df["delivery_min"] - df["prediction"]

    residual_table = (
        df.groupby("cluster")["residual"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )
    residual_table.to_csv(
        "outputs/part_c_residual_by_cluster.csv",
        index=False,
        float_format="%.4f"
    )

    flagged = sorted(
        residual_table.loc[residual_table["residual"] > 0.5, "cluster"].tolist()
    )
    flagged_text = "; ".join(flagged) if flagged else "none"

    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": float(full_r2),
        "full_model_coef_evening_peak": float(full_table.loc["evening_peak", "coef"]),
        "full_model_coef_riders": float(full_table.loc["riders_per_open_order", "coef"]),
        "model_n": int(model_n),
        "model_r2": float(model_r2),
        "coef_intercept": float(final_table.loc["intercept", "coef"]),
        "p_intercept": float(final_table.loc["intercept", "p_value"]),
        "coef_items": float(final_table.loc["items", "coef"]),
        "p_items": float(final_table.loc["items", "p_value"]),
        "coef_distance_km": float(final_table.loc["distance_km", "coef"]),
        "p_distance_km": float(final_table.loc["distance_km", "p_value"]),
        "coef_evening_peak": float(final_table.loc["evening_peak", "coef"]),
        "p_evening_peak": float(final_table.loc["evening_peak", "p_value"]),
        "coef_fruits_veg": float(final_table.loc["fruits_veg", "coef"]),
        "p_fruits_veg": float(final_table.loc["fruits_veg", "p_value"]),
        "fix_rank_1": ranked_fixes[0][0],
        "fix_rank_1_minutes_saved": float(ranked_fixes[0][1]),
        "fix_rank_2": ranked_fixes[1][0],
        "fix_rank_2_minutes_saved": float(ranked_fixes[1][1]),
        "fix_rank_3": ranked_fixes[2][0],
        "fix_rank_3_minutes_saved": float(ranked_fixes[2][1]),
        "clusters_flagged_residual_gt_0_5": flagged_text,
        "top_residual_cluster": str(residual_table.iloc[0]["cluster"]),
        "top_residual_cluster_mean": float(residual_table.iloc[0]["residual"]),
    }

    os.makedirs("outputs", exist_ok=True)
    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("Part C complete. Results and two tables written to outputs/.")
    print("\nCorrelation checks:")
    print(f"corr_riders_evening_peak = {fmt(corr_riders_evening_peak)}")
    print(f"corr_items_distance = {fmt(corr_items_distance)}")
    print("\nFull model R-squared:", fmt(full_r2))
    print("Full model coefficients:")
    print(full_table.to_string())
    print("\nFinal model:")
    print(final_table.to_string())
    print("\nFix ranking:")
    for rank, (fix_name, minutes) in enumerate(ranked_fixes, start=1):
        print(f"{rank}. {fix_name} = {fmt(minutes)}")
    print("\nResidual by cluster:")
    print(residual_table.to_string(index=False))
    print("\nComplete Part C results:")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")


if __name__ == "__main__":
    main()
