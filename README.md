# Curtin University (Singapore & Perth) — HD (80%+) Rubric Checklists & Code Debugging Guide

> **Full 80-Course Interactive Self-Check Portal**: **[https://yueyang-academy.pages.dev/](https://yueyang-academy.pages.dev/)**  
> **1-on-1 Live Academic Coaching & Rubric Diagnostic (Master/PhD Tutors)**: **WeChat: `Zsngsg123`** | **Email: `nmgyykz01@163.com`** *(Strict academic integrity: 1-on-1 concept teaching, live code/model debugging, past-paper exam prep, and student draft rubric feedback — zero ghostwriting.)*

<p align="center">
  <img src="./assets/yueyang_wechat_qr_card.png" alt="Yueyang Academy Official WeChat Zsngsg123" width="520" />
</p>

---

## High-Risk Curtin Units Covered (T3A / Semester 1 & 2 Final Exam & 40%–50% Project Checklists)

| Faculty / Stream | Core Unit Codes | Top 20-Mark Deduction Traps Fixed in This Repo |
| :--- | :--- | :--- |
| **Finance & Portfolio Management** | `FNCE2000`, `FNCE2003`, `FNCE3000`, `FNCE3001`, `INVE3000`, `INVE3001` | Excel Solver 0%/100% corner weights (daily vs. `252x` annualized covariance matrix), WACC unlevered/relevered Beta mismatch, 3-statement `2x Delta NWC` sign errors, VaR/CVaR backtesting |
| **Econometrics & Applied Statistics** | `ECOM1000`, `ECOM2001`, `ECON1000`, `STAT1000` | RStudio / Stata heteroskedasticity (`HC1` / `vce(robust)`), `VIF` multicollinearity, joint `ADF + KPSS` unit-root checks, Panel `xtreg`/`reghdfe` Hausman & DID parallel trends |
| **Accounting & Business Law** | `ACCT1002`, `ACCT2000`, `ACCT2011`, `ACCT2013`, `ACCT3000`, `BLAW1002`, `BLAW2012` | IFRS 16 lease schedules, deferred tax temporary differences, consolidation eliminations, IRAC case-law application vs. pure rule summary |
| **Computing, Unix C & Software Eng.** | `COMP1000`, `COMP1002`, `ISAD1000`, `CNCO3003`, `ISYS1000` | Linux autograder `Valgrind` zero-leak checks on error branches, `CRLF` input parsing, UML signature desync, SQL `3NF` transitive dependency removal |
| **Management & Marketing** | `MGMT2015`, `MGMT3000`, `MGMT3010`, `MKTG1000`, `MKTG2002` | Moving from 53% descriptive framework summary to 80%+ HD critical synthesis with peer-reviewed evidence & implementation risk matrices |

---

## Quick Diagnostic Scripts Included

- [`diagnostics/econometrics_ols_panel_garch_check.py`](./diagnostics/econometrics_ols_panel_garch_check.py) — Joint `ADF + KPSS` stationarity audit, HC1 robust standard errors, and rolling 1-step ARIMA verification.
- [`diagnostics/portfolio_dcf_solver_verifier.py`](./diagnostics/portfolio_dcf_solver_verifier.py) — `scipy.optimize` SLSQP cross-checker to debug Excel Solver Markowitz Efficient Frontier weights & Monte Carlo Project NPV sensitivity.

---

## Need a Pre-Submission Rubric Check or 72-Hour Exam Cram Plan?

Scan the WeChat card below (or search WeChat ID **`Zsngsg123`**) and send your **Unit Code + Assessment Rubric / Error Log** for a fast diagnostic match with a Master/PhD tutor in your exact discipline:

<p align="center">
  <img src="./assets/yueyang_wechat_qr_card.png" alt="Scan WeChat QR Code Zsngsg123" width="460" />
</p>

- **Interactive 80-Unit Portal**: [https://yueyang-academy.pages.dev/](https://yueyang-academy.pages.dev/)
- **WeChat ID**: `Zsngsg123`
- **Email**: `nmgyykz01@163.com`
