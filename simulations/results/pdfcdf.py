import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import expon, uniform

def load_omnet_vector_csv(filepath, data_column='vecvalue'):
    """
    Loads vector data from an OMNeT++ exported CSV-R or scavetool file.
    Using 'vecvalue' as the default column name based on your scavetool results.
    """
    try:
        df = pd.read_csv(filepath)
        if data_column not in df.columns:
            print(f"Column '{data_column}' not found in {filepath}. Available: {df.columns.tolist()}")
            return np.array([])

        raw_data = df[data_column].dropna().values

        # Handle data if it's stored as a space-separated string
        if len(raw_data) > 0 and isinstance(raw_data[0], str):
            parsed_data = np.array([float(x) for string_val in raw_data for x in string_val.split()])
            return parsed_data
        else:
            return raw_data.astype(float)

    except FileNotFoundError:
        print(f"Error: Could not find '{filepath}'. Ensure the 'results' folder exists.")
        return np.array([])
    except Exception as e:
        print(f"Error parsing '{filepath}': {e}")
        return np.array([])

def plot_analysis(data_dict, title, dist):
    """
    Plots PDF and CDF comparisons for 100, 1000, and 10000 messages.
    """
    sizes = [100, 1000, 10000]
    fig, axes = plt.subplots(3, 2, figsize=(12, 14))
    fig.suptitle(f"Analysis for {title}", fontsize=18, fontweight='bold')

    for i, n in enumerate(sizes):
        sample = data_dict.get(n, np.array([]))
        
        if len(sample) == 0:
            axes[i, 0].text(0.5, 0.5, f"No Data for N={n}", ha='center', va='center')
            axes[i, 1].text(0.5, 0.5, f"No Data for N={n}", ha='center', va='center')
            continue
        
        # Calculate Sample Stats for the labels required by the exercise
        s_mean = np.mean(sample)
        s_std = np.std(sample)
        
        # Determine max_val for theoretical lines and axes
        if "Uniform" in title:
            max_val = 2.5 # Provide room to show the distribution hitting zero
        else:
            max_val = np.max(sample) if len(sample) > 0 else 6.0
            
        t = np.linspace(0, max_val, 1000)

        # 1. Histogram + Theoretical PDF
        axes[i, 0].hist(sample, bins=40, density=True, alpha=0.6, label='Empirical', color='skyblue')
        axes[i, 0].plot(t, dist.pdf(t), 'r-', lw=2.5, label='Theoretical PDF')
        
        axes[i, 0].set_title(f"PDF Comparison (N={n} Run)", fontsize=10)
        axes[i, 0].set_xlabel(f"Sample Mean: {s_mean:.3f} | Sample StdDev: {s_std:.3f}", fontweight='bold')
        axes[i, 0].legend()
        axes[i, 0].grid(True, linestyle='--', alpha=0.7)

        # 2. Empirical CDF + Theoretical CDF
        sorted_sample = np.sort(sample)
        yvals = np.arange(1, len(sorted_sample) + 1) / float(len(sorted_sample))
        
        axes[i, 1].plot(t, dist.cdf(t), 'r--', lw=2.5, label='Theoretical CDF', zorder=2)
        axes[i, 1].step(sorted_sample, yvals, label='Empirical CDF', where='post', color='navy', lw=1.5, zorder=3)
        
        axes[i, 1].set_title(f"CDF Comparison (N={n} Run)", fontsize=10)
        axes[i, 1].set_ylabel("Probability")
        axes[i, 1].legend(loc='lower right')
        axes[i, 1].grid(True, linestyle='--', alpha=0.7)

        # --- FINAL AXIS LIMITS: FIXES THE 1.0 CUTOFF BUG ---
        axes[i, 0].set_xlim([0, max_val])
        axes[i, 1].set_xlim([0, max_val])

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()

exp_filenames = {
    100:   'exp_100.csv',
    1000:  'exp_1000.csv',
    10000: 'exp_10000.csv'
}

uni_filenames = {
    100:   'uni_100.csv',
    1000:  'uni_1000.csv',
    10000: 'uni_10000.csv'
}

print("Loading Exponential Data...")
exp_data = {n: load_omnet_vector_csv(file, data_column='vecvalue') for n, file in exp_filenames.items()}

print("Loading Uniform Data...")
uni_data = {n: load_omnet_vector_csv(file, data_column='vecvalue') for n, file in uni_filenames.items()}

# 3. Generate the final Plots
plot_analysis(exp_data, "Exponential Distribution (λ=1)", expon(scale=1))
plot_analysis(uni_data, "Uniform Distribution U(0,2)", uniform(loc=0, scale=2))