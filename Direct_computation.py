

import numpy as np

# Data from the table
station1 = np.array([53,36,47,55,40,52,39,40])
station2 = np.array([35,34,37,31,32,42,28,32])
station3 = np.array([31,17,17,17,19,20,21,21])
station4 = np.array([37,21,31,23,26,27,21,21])
station5 = np.array([40,30,45,43,45,26,36,36])
station6 = np.array([43,18,26,37,37,32,28,35])

groups = [station1, station2, station3,
          station4, station5, station6]

# Number of groups
k = len(groups)

# Total number of observations
N = sum(len(g) for g in groups)

# Grand mean
grand_mean = np.mean(np.concatenate(groups))

# Group means
group_means = [np.mean(g) for g in groups]

# ---------- SSr (Between Groups) ----------
SSr = sum(len(g) * (np.mean(g) - grand_mean)**2 for g in groups)

# ---------- SSe (Within Groups) ----------
SSe = sum(sum((x - np.mean(g))**2 for x in g) for g in groups)

# ---------- Total Sum of Squares ----------
SST = SSr + SSe

# Degrees of freedom
df_r = k - 1
df_e = N - k

# Mean squares
MSr = SSr / df_r
MSe = SSe / df_e

# F statistic
F = MSr / MSe

# Results
print("ANOVA by Direct Computation ")
print(f"Grand Mean = {grand_mean:.4f}")

print("\nSSr (Between Groups) =", round(SSr, 4))
print("SSe (Within Groups)  =", round(SSe, 4))
print("SST (Total)          =", round(SST, 4))

print("\nDegrees of Freedom")
print("df_r =", df_r)
print("df_e =", df_e)

print("\nMean Squares")
print("MSr =", round(MSr, 4))
print("MSe =", round(MSe, 4))

print("\nF statistic =", round(F, 4))