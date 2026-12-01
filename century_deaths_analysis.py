"""A century of Irish deaths: tuberculosis, heart disease and cancer, 1922 to 2023.
CSO PxStat table VSD56 (deaths and death rate per 100,000 by cause and sex).
Independent learning exercise on public data. Run: python century_deaths_analysis.py (pandas, matplotlib, theme.py)."""
import os, urllib.request, pandas as pd, theme as T

API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/%s/CSV/1.0/en"
if not os.path.exists("VSD56.csv"):
    urllib.request.urlretrieve(API % "VSD56", "VSD56.csv")

CAUSES = ["All causes of death", "Tuberculosis deaths", "Heart disease deaths", "Cancer deaths"]
SHORT = {"All causes of death": "All causes", "Tuberculosis deaths": "Tuberculosis",
         "Heart disease deaths": "Heart disease", "Cancer deaths": "Cancer"}

d = pd.read_csv("VSD56.csv", encoding="utf-8-sig")
d = d[(d.Sex == "All sexes") & (d["Cause of Death"].isin(CAUSES))].copy()
d["Year"] = d.Year.astype(int)
d["VALUE"] = pd.to_numeric(d.VALUE, errors="coerce")
deaths = d[d["Statistic Label"] == "Deaths"].pivot_table(index="Year", columns="Cause of Death", values="VALUE")
rates = d[d["Statistic Label"] == "Death rate per 100,000 persons"].pivot_table(index="Year", columns="Cause of Death", values="VALUE")

# ---- Validation ------------------------------------------------------------
# 1. Every cause in every year has both a count and a rate.
assert not deaths.isna().any().any() and not rates.isna().any().any(), "missing values"
assert len(deaths) == 102 and deaths.index.min() == 1922 and deaths.index.max() == 2023

# 2. The three cause groups never exceed all causes.
groups = deaths[["Tuberculosis deaths", "Heart disease deaths", "Cancer deaths"]].sum(axis=1)
assert (groups <= deaths["All causes of death"]).all()

# 3. Each cause's rate and count must imply the same population, because the rate
#    is per head of the same population. Where a count is tiny the published rate
#    is rounded and the implied population drifts, so compare only years with
#    at least 100 deaths in that group.
implied = 100000 * deaths / rates
big = deaths >= 100
spread = (implied.max(axis=1) / implied.min(axis=1) - 1) * 100
spread_big = spread[big.all(axis=1)]
print(f"Implied population, years where all four groups have 100+ deaths ({int(big.all(axis=1).sum())} years): "
      f"max spread {spread_big.max():.2f}% (worst year {spread_big.idxmax()})")
assert spread_big.max() < 2.0, "rate and count imply different populations"
print(f"Years with a group under 100 deaths: {int((~big.all(axis=1)).sum())} (spread up to {spread.max():.0f}% there, from rounding)")

pop = implied["All causes of death"]
print(f"Implied population: {pop.loc[1922]:,.0f} in 1922, {pop.loc[2023]:,.0f} in 2023")

# ---- Results ---------------------------------------------------------------
share = (deaths[CAUSES[1:]].div(deaths["All causes of death"], axis=0) * 100)
share.columns = [SHORT[c] for c in share.columns]
rate_out = rates.copy(); rate_out.columns = [SHORT[c] for c in rate_out.columns]
death_out = deaths.copy(); death_out.columns = [SHORT[c] for c in death_out.columns]

share.round(2).to_csv("share_of_all_deaths_pct.csv")
rate_out.round(1).to_csv("death_rates_per_100k.csv")
death_out.to_csv("deaths_per_year.csv")
implied.round(0).to_csv("implied_population_check.csv")

heart_peak = rate_out["Heart disease"].idxmax()
print("\nShares of all deaths (%):")
print(share.loc[[1922, 1950, 1960, 1980, 2000, 2023]].round(2).to_string())
print("\nRates per 100,000:")
print(rate_out.loc[[1922, 1950, 1960, 1980, 2000, 2023]].round(1).to_string())
print(f"\nHeart disease rate peaks in {heart_peak} at {rate_out['Heart disease'].loc[heart_peak]:.1f} per 100,000")
print(f"TB rate {rate_out['Tuberculosis'].loc[1922]:.1f} (1922) to {rate_out['Tuberculosis'].loc[2023]:.1f} (2023); "
      f"deaths {int(death_out['Tuberculosis'].loc[1922])} to {int(death_out['Tuberculosis'].loc[2023])}")
print(f"Cancer share {share['Cancer'].loc[1922]:.1f}% to {share['Cancer'].loc[2023]:.1f}%; "
      f"cancer rate {rate_out['Cancer'].loc[1922]:.1f} to {rate_out['Cancer'].loc[2023]:.1f}")
print(f"All-cause rate {rate_out['All causes'].loc[1922]:.1f} to {rate_out['All causes'].loc[2023]:.1f} "
      f"({100*(rate_out['All causes'].loc[2023]/rate_out['All causes'].loc[1922]-1):+.1f}%)")
print(f"All-cause deaths {int(death_out['All causes'].loc[1922]):,} to {int(death_out['All causes'].loc[2023]):,}")

# ---- Chart 1: share of all deaths -----------------------------------------
COL = {"Tuberculosis": T.ACC, "Heart disease": T.HI, "Cancer": "#FFFFFF"}
f = T.fig(); T.header(f, "Project 17  |  CSO deaths by cause, 1922 to 2023", "TB's share collapsed, cancer's rose five-fold")
ax = f.add_axes([.075, .215, .55, .56])
for c in ["Tuberculosis", "Heart disease", "Cancer"]:
    ax.plot(share.index, share[c], color=COL[c], lw=2.6, label=c)
    ax.text(2024.5, share[c].loc[2023], f"{share[c].loc[2023]:.2f}%" if c == "Tuberculosis" else f"{share[c].loc[2023]:.1f}%",
            color=COL[c], fontsize=13, fontweight="bold", va="center")
ax.set_xlim(1920, 2036); ax.set_ylim(0, 38); ax.set_yticks([0, 10, 20, 30]); ax.set_yticklabels(["0", "10", "20", "30%"])
ax.set_xticks([1922, 1940, 1960, 1980, 2000, 2023]); ax.tick_params(labelsize=13)
ax.set_title("Share of all registered deaths, %", color=T.TXT, fontsize=14, loc="left", pad=8)
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.13), ncol=3, frameon=False, fontsize=13, labelcolor=T.TXT, handlelength=1.6)
ax.text(1923, share["Tuberculosis"].loc[1922] + 1.4, "10.4%", color=T.ACC, fontsize=12, fontweight="bold")
T.big(f, .70, .78, "152.7", "TB deaths per 100,000 in 1922, against 0.3 in 2023", T.ACC, w=25)
f.text(.70, .50, "5.7% to 28.7%", color="#FFFFFF", fontsize=31, fontweight="bold", va="top")
f.text(.70, .36, "cancer's share of all deaths,\n1922 to 2023", color=T.MUTED, fontsize=15, va="top")
T.footer(f, "Source: CSO PxStat VSD56, deaths and death rates by cause, both sexes. Crude rates, not age-standardised.")
f.savefig("century_share_chart.png", dpi=120)
f.savefig("/downloads/theme/p17_post.png")

# ---- Chart 2: rates per 100,000 on a log scale -----------------------------
f = T.fig(); T.header(f, "Project 17  |  CSO death rates per 100,000, 1922 to 2023", "The TB rate fell 500-fold, the cancer rate doubled")
ax = f.add_axes([.085, .215, .55, .56])
for c in ["Tuberculosis", "Heart disease", "Cancer"]:
    ax.plot(rate_out.index, rate_out[c], color=COL[c], lw=2.6, label=c)
    yv = rate_out[c].loc[2023] * (0.72 if c == "Heart disease" else 1.0)
    ax.text(2024.5, yv, f"{rate_out[c].loc[2023]:.1f}", color=COL[c], fontsize=13, fontweight="bold", va="center")
ax.set_yscale("log"); ax.set_xlim(1920, 2036); ax.set_ylim(0.2, 1400)
ax.set_yticks([0.3, 1, 10, 100, 400]); ax.set_yticklabels(["0.3", "1", "10", "100", "400"])
ax.set_xticks([1922, 1940, 1960, 1980, 2000, 2023]); ax.tick_params(labelsize=13)
ax.set_title("Deaths per 100,000 population, log scale", color=T.TXT, fontsize=14, loc="left", pad=8)
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.13), ncol=3, frameon=False, fontsize=13, labelcolor=T.TXT, handlelength=1.6)
T.big(f, .70, .78, f"{rate_out['Heart disease'].loc[heart_peak]:.0f}",
      f"heart disease deaths per 100,000 at the {heart_peak} peak, {rate_out['Heart disease'].loc[2023]:.0f} in 2023", T.HI, w=25)
T.big(f, .70, .50, "-54%", "all-cause death rate, 1,474 per 100,000 in 1922 to 675 in 2023", T.TXT, w=25)
T.footer(f, "Source: CSO PxStat VSD56. Both sexes. Crude rates: the population grew and aged over the century.")
f.savefig("century_rates_chart.png", dpi=120)
print("\nwrote century_share_chart.png, century_rates_chart.png")
