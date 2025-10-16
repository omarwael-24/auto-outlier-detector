
def outlier_report(df, show_plots=True, save_plots=False, plot_dir="outlier_plots"):
    summary = []
    numeric_cols = df.select_dtypes(include=np.number).columns

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        mask = (df[col] < lower_bound) | (df[col] > upper_bound)
        num_outliers = mask.sum()
        percent_outliers = round(100 * num_outliers / len(df), 2)

        if num_outliers > 0:
            summary.append({
                "Column": col,
                "Num_Outliers": num_outliers,
                "Percent_Outliers": percent_outliers,
                "Lower_Bound": round(lower_bound, 2),
                "Upper_Bound": round(upper_bound, 2),
                "Min": round(df[col].min(), 2),
                "Max": round(df[col].max(), 2)
            })

            if show_plots or save_plots:
                plt.figure(figsize=(10, 4))
                plt.subplot(1, 2, 1)
                sns.boxplot(x=df[col], color="#4C72B0")
                plt.title(f"Boxplot: {col}")

                plt.subplot(1, 2, 2)
                sns.histplot(df[col], bins=30, kde=True, color="#55A868")
                plt.axvline(lower_bound, color="red", linestyle="--", label="Lower Bound")
                plt.axvline(upper_bound, color="red", linestyle="--", label="Upper Bound")
                plt.title(f"Histogram: {col}")
                plt.legend()

                plt.tight_layout()

                if save_plots:
                    import os
                    os.makedirs(plot_dir, exist_ok=True)
                    plt.savefig(f"{plot_dir}/{col}_outlier.png")

                if show_plots:
                    plt.show()
                else:
                    plt.close()

    summary_df = pd.DataFrame(summary)
    summary_df = summary_df.sort_values("Percent_Outliers", ascending=False).reset_index(drop=True)
    
    
    return summary_df
