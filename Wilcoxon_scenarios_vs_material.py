import numpy as np
from scipy import stats

# Παράδειγμα δεδομένων (47 εκπαιδευτικοί)
# Βαθμολογίες για "μελέτη διδακτικών σεναρίων"
scenarios = np.array([4, 5, 4, 2, 5, 4, 1, 5, 4, 3,
                      2, 4, 3, 3, 3, 5, 3, 1, 4, 3,
                      1, 4, 4, 5, 4, 3, 4, 1, 5, 4,
                      5, 4, 5, 3, 2, 5, 4, 4, 5, 2,
                      2, 1, 5, 4, 3, 3, 4])

# Βαθμολογίες για "μελέτη διδακτικού υλικού"
material = np.array([3, 5, 4, 4, 5, 4, 1, 5, 4, 3,
                     2, 5, 4, 3, 4, 5, 3, 3, 2, 5,
                     4, 4, 4, 5, 4, 3, 4, 1, 5, 4,
                     5, 3, 5, 3, 5, 5, 5, 4, 5, 2,
                     5, 5, 4, 4, 4, 3, 4])

# --- Έλεγχος κανονικότητας διαφορών ---
diff = scenarios - material
shapiro_test = stats.shapiro(diff)
print("Shapiro-Wilk test:", shapiro_test)

# --- Paired t-test ---
t_stat, p_val = stats.ttest_rel(scenarios, material)
print("Paired t-test: t =", t_stat, ", p =", p_val)

# --- Wilcoxon signed-rank test ---
w_stat, p_val_w = stats.wilcoxon(scenarios, material)
print("Wilcoxon test: W =", w_stat, ", p =", p_val_w)
