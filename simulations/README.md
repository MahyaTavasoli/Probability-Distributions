Probability Distributions

## Overview
Analysis of packet inter-arrival times in a **Sender-Receiver**. We compare **Uniform $U(0,2)$** and **Exponential $Exp(1)$** distributions using 100, 1000, and 10000 message samples.

## Repository Structure
*   **`src/`**: C++ (`.cc`), NED (`.ned`), and `package.ned` files.
*   **`simulations/`**: `omnetpp.ini` and network NED files.
*   **`results/`**: Data exports (`.csv`), `scavetool_commands.txt`, and analysis script (`.py`).
*   **`generated_plots/`**: Comparisons of empirical histograms and theoretical PDFs/CDFs.
*   **`presentation/`**: Final results PDF and statistical summary table.

## Quick Start
1.  **Run**: Simulate both distributions for $N=100, 1000, 10000$.
2.  **Export**: Run the commands in `scavetool_commands.txt` to generate CSVs.
3.  **Analyze**: Run the Python script in the `results/` folder.

## Theoretical Benchmarks
| Distribution | Mean | Std. Dev |
| :--- | :--- | :--- |
| **Uniform $U(0,2)$** | 1.0 | 0.577 |
| **Exponential $Exp(1)$** | 1.0 | 1.0 |

---
**Note:** Built with **OMNeT++ 6.x** and **Python 3**. All build artifacts are ignored via `.gitignore`.
