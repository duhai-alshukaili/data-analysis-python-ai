"""
Day 3 - Lab 3.1: Evaluate the AI's Test Recommendation -- REFERENCE
Course: Data Analysis with Python and AI  |  UTAS-Ibri, October 2026

The workflow the class converges on. Every departure from the AI's
answer is justified by a check you can point to.

Audit verdicts on the AI's recommendations:
  Q1 "independent t-test, normality can be assumed"
     -> Right test FAMILY, wrong variant, unchecked claim. n = 10 per
        group. Levene p = 0.0005: variances differ (SD 17 vs 5), so
        Student's t is misapplied -> Welch's t. Normality: Shapiro
        finds no violation, but with n = 10 the honest statement is
        "no evidence against", backed by a Q-Q plot, plus a
        rank-based check (Mann-Whitney) as a sensitivity analysis.
  Q1 interpretation "proves that running causes"
     -> Overreach twice: p-values never prove, and subjects were
        observed under conditions, so wording must stay associational
        unless the design was randomized (here: describe the design!).
  Q2 "independent t-test on the two time points"
     -> WRONG TEST. Same 10 runners measured twice: the samples are
        paired by subject. The paired t-test analyzes within-person
        change; the independent test answers a question about two
        unrelated populations that nobody asked. It is invalid even
        though its p-value happens to be small too.
"""

import numpy as np
import seaborn as sns
from scipy import stats

ex = sns.load_dataset("exercise")
e30 = ex[ex["time"] == "30 min"]
running = e30.loc[e30["kind"] == "running", "pulse"]
resting = e30.loc[e30["kind"] == "rest", "pulse"]

# ======================================================================
# Q1 -- running vs rest at 30 minutes (independent groups, n=10 each)
# ======================================================================

# -- Check assumptions BEFORE testing ----------------------------------
print("--- Q1 checks ---")
print(f"n: {len(running)} vs {len(resting)}")
print(f"SD: running {running.std():.1f} vs rest {resting.std():.1f}")
print(f"Shapiro running p = {stats.shapiro(running).pvalue:.3f}, "
      f"rest p = {stats.shapiro(resting).pvalue:.3f}")
lev = stats.levene(running, resting)
print(f"Levene p = {lev.pvalue:.4f}  -> variances differ; use Welch")

# -- Welch's t-test (does not assume equal variances) ------------------
t, p = stats.ttest_ind(running, resting, equal_var=False)

# -- Effect size: Cohen's d on pooled SD (report with the caveat that
#    variances differ; Glass's delta -- using the control SD -- is a
#    defensible alternative here) --------------------------------------
n1, n2 = len(running), len(resting)
pooled_sd = np.sqrt(((n1-1)*running.std()**2 + (n2-1)*resting.std()**2)
                    / (n1 + n2 - 2))
d = (running.mean() - resting.mean()) / pooled_sd
glass = (running.mean() - resting.mean()) / resting.std()

print(f"Welch t = {t:.2f}, p = {p:.2e}, Cohen's d = {d:.2f} "
      f"(Glass delta = {glass:.2f})")

# -- Sensitivity: rank-based test agrees? ------------------------------
u, p_u = stats.mannwhitneyu(running, resting)
print(f"Mann-Whitney p = {p_u:.2e}  (agrees -> conclusion is sturdy)")

# -- Defensible wording ------------------------------------------------
# "At 30 minutes, pulse was substantially higher in the running
#  condition than at rest (Welch t(?df) = 6.15, p < 0.001, d ~ 2.7).
#  Group variances differed, so Welch's correction was applied; a
#  rank-based test led to the same conclusion."
# Note what is absent: 'proves', 'causes', and any claim the data
# cannot carry. Whether causal language is possible depends on the
# study design -- state the design, then choose the verbs.

# ======================================================================
# Q2 -- minute 1 vs minute 30 within the same runners (PAIRED)
# ======================================================================

print("\n--- Q2 (paired design) ---")
runners = ex[ex["kind"] == "running"]
r1 = runners[runners["time"] == "1 min"].sort_values("id")["pulse"].to_numpy()
r30 = runners[runners["time"] == "30 min"].sort_values("id")["pulse"].to_numpy()

diff = r30 - r1
print(f"mean change: +{diff.mean():.1f} bpm "
      f"(each subject vs themself)")
print(f"Shapiro on DIFFERENCES p = {stats.shapiro(diff).pvalue:.3f}")

t, p = stats.ttest_rel(r30, r1)
dz = diff.mean() / diff.std(ddof=1)
print(f"paired t = {t:.2f}, p = {p:.2e}, dz = {dz:.2f}")

# If the differences had failed normality (small n!), the rank-based
# paired alternative:
w, p_w = stats.wilcoxon(r30, r1)
print(f"Wilcoxon signed-rank p = {p_w:.4f}  (sensitivity check)")

# ======================================================================
# The transferable checklist (this is the lab's real deliverable)
# ======================================================================
# 1. DESIGN first: independent groups, or the same units re-measured?
# 2. n per group -- small n weakens both tests and normality checks.
# 3. Variances: compare SDs, run Levene; default to Welch if unsure.
# 4. Normality: Shapiro + Q-Q plot; for paired tests, check the
#    DIFFERENCES, not the raw groups.
# 5. Effect size, always -- p answers 'anything?', not 'how much?'.
# 6. Sensitivity: does a rank-based test agree with the parametric one?
# 7. Wording: no 'proves'; causal verbs only if the design earns them.
