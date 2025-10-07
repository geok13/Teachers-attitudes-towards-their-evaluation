import numpy as np
from scipy import stats

# Παράδειγμα δεδομένων (47 εκπαιδευτικοί)
# Βαθμολογίες για "μελέτη αναλυτικού προγράμματος"
curriculum = np.array([4, 5, 5, 5, 5, 3, 5, 4, 5, 4,
                      4, 5, 5, 5, 5, 5, 4, 2, 5, 5,
                      2, 5, 4, 5, 4, 4, 4, 5, 5, 4,
                      4, 4, 5, 5, 4, 5, 2, 5, 4, 2,
                      3, 3, 4, 4, 5, 4, 5])

# Βαθμολογίες για "μελέτη οδηγού εκπαιδευτικού"
t_guide = np.array([4, 3, 3, 5, 4, 3, 4, 4, 5, 3,
                     3, 4, 4, 5, 5, 3, 3, 1, 5, 5,
                     2, 4, 3, 4, 1, 3, 2, 3, 5, 4,
                     2, 4, 5, 5, 4, 3, 2, 5, 4, 3,
                     2, 3, 3, 3, 5, 5, 5])

# --- Έλεγχος κανονικότητας διαφορών ---
diff = curriculum - t_guide
shapiro_test = stats.shapiro(diff)
print("Shapiro-Wilk test:", shapiro_test)

# --- Paired t-test ---
t_stat, p_val = stats.ttest_rel(curriculum, t_guide)
print("Paired t-test: t =", t_stat, ", p =", p_val)

# --- Wilcoxon signed-rank test ---
w_stat, p_val_w = stats.wilcoxon(curriculum, t_guide)
print("Wilcoxon test: W =", w_stat, ", p =", p_val_w)
