import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from .constants import INDIA_PEERS, KEY_FINDINGS, RD_ORDER, RD_PALETTE


def _style_axes(ax) -> None:
    ax.set_facecolor("#0e1117")
    ax.tick_params(colors="white")
    ax.grid(True, alpha=0.2)
    for spine in ax.spines.values():
        spine.set_visible(False)


def plot_hhi(hhi_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(12, 7), facecolor="#0e1117")
    _style_axes(ax)

    ax.plot(
        hhi_df["decade"],
        hhi_df["hhi"],
        color="#4cc9f0",
        linewidth=2.8,
        marker="o",
        markersize=7,
        label="HHI Score",
    )
    ax.fill_between(hhi_df["decade"], hhi_df["hhi"], color="#4cc9f0", alpha=0.15)
    ax.axhline(
        y=0.25,
        color="#ff4d6d",
        linestyle="--",
        linewidth=1.5,
        label="Concentrated market threshold (0.25)",
    )
    ax.set_title("HHI of Nobel Laureate Birth Countries by Decade", fontsize=15, color="white")
    ax.set_xlabel("Decade", fontsize=12, color="white")
    ax.set_ylabel("HHI (Concentration Index)", fontsize=12, color="white")
    ax.set_xticks(hhi_df["decade"])
    ax.set_xticklabels([f"{d}s" for d in hhi_df["decade"]], rotation=45, color="white")

    peak_row = hhi_df[hhi_df["hhi"] == hhi_df["hhi"].max()].iloc[0]
    ax.annotate(
        f"Peak: {peak_row['hhi']:.3f}",
        xy=(peak_row["decade"], peak_row["hhi"]),
        xytext=(peak_row["decade"] + 10, peak_row["hhi"] + 0.03),
        arrowprops=dict(arrowstyle="->", color="#ff4d6d"),
        fontsize=10,
        color="#ff4d6d",
    )
    leg = ax.legend(facecolor="#0e1117", edgecolor="none")
    for txt in leg.get_texts():
        txt.set_color("white")
    fig.tight_layout()
    return fig


def plot_normalized_rankings(merged_filtered: pd.DataFrame, top_n: int = 15):
    top_population = merged_filtered.sort_values("prizes_per_100m", ascending=False).head(top_n)
    top_gdp = merged_filtered.sort_values("prizes_per_trillion_gdp", ascending=False).head(top_n)

    fig, axes = plt.subplots(1, 2, figsize=(20, 10), facecolor="#0e1117")
    for ax in axes:
        _style_axes(ax)

    palette_left = {
        c: ("#ffae00" if c == "United States of America" else "#4cc9f0")
        for c in top_population["country"]
    }
    sns.barplot(
        data=top_population,
        x="prizes_per_100m",
        y="country",
        hue="country",
        dodge=False,
        legend=False,
        ax=axes[0],
        palette=palette_left,
    )
    axes[0].set_title("Nobel Prizes per 100 Million People", fontsize=14, color="white")
    axes[0].set_xlabel("Prizes per 100M", fontsize=12, color="white")
    axes[0].set_ylabel("")

    palette_right = {c: "#ff4d6d" for c in top_gdp["country"]}
    sns.barplot(
        data=top_gdp,
        x="prizes_per_trillion_gdp",
        y="country",
        hue="country",
        dodge=False,
        legend=False,
        ax=axes[1],
        palette=palette_right,
    )
    axes[1].set_title("Nobel Prizes per Trillion USD GDP", fontsize=14, color="white")
    axes[1].set_xlabel("Prizes per Trillion USD", fontsize=12, color="white")
    axes[1].set_ylabel("")

    for container in axes[0].containers:
        axes[0].bar_label(container, fmt="%.2f", color="white", padding=3)
    for container in axes[1].containers:
        axes[1].bar_label(container, fmt="%.2f", color="white", padding=3)

    fig.suptitle("Who Punches Above Their Weight?", fontsize=18, color="white", y=1.02)
    fig.tight_layout()
    return fig


def plot_rd_trajectory(rd_long: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(13, 7), facecolor="#0e1117")
    _style_axes(ax)

    sns.lineplot(
        data=rd_long,
        x="year",
        y="rd_pct_gdp",
        hue="country",
        hue_order=RD_ORDER,
        palette=RD_PALETTE,
        linewidth=2.7,
        marker="o",
        ax=ax,
    )
    ax.axhline(y=2.0, color="white", linestyle="--", linewidth=1.2, alpha=0.7, label="2% R&D threshold")

    latest = rd_long[rd_long["year"] == rd_long["year"].max()]
    india_latest = latest[latest["country"] == "India"]
    china_latest = latest[latest["country"] == "China"]
    if not india_latest.empty:
        india = india_latest.iloc[0]
        ax.annotate(
            f"India: {india['rd_pct_gdp']:.2f}%",
            xy=(india["year"], india["rd_pct_gdp"]),
            xytext=(india["year"] - 6, india["rd_pct_gdp"] + 0.25),
            arrowprops=dict(arrowstyle="->", color="#ff4d6d"),
            color="#ff4d6d",
            fontsize=10,
        )
    if not china_latest.empty:
        china = china_latest.iloc[0]
        ax.annotate(
            f"China: {china['rd_pct_gdp']:.2f}%",
            xy=(china["year"], china["rd_pct_gdp"]),
            xytext=(china["year"] - 6, china["rd_pct_gdp"] + 0.35),
            arrowprops=dict(arrowstyle="->", color="#4cc9f0"),
            color="#4cc9f0",
            fontsize=10,
        )

    ax.set_title("R&D Spending Trajectories: India vs China and Advanced Economies", fontsize=15, color="white")
    ax.set_xlabel("Year", fontsize=12, color="white")
    ax.set_ylabel("R&D Spending (% of GDP)", fontsize=12, color="white")

    leg = ax.legend(facecolor="#0e1117", edgecolor="none", fontsize=10)
    for txt in leg.get_texts():
        txt.set_color("white")
    fig.tight_layout()
    return fig


def plot_india_reality(merged_filtered: pd.DataFrame):
    peer_data = merged_filtered[merged_filtered["country"].isin(INDIA_PEERS)].copy()

    fig, axes = plt.subplots(1, 3, figsize=(22, 7), facecolor="#0e1117")
    for ax in axes:
        _style_axes(ax)

    def make_palette(countries, highlight="India", hi_color="#ff4d6d", base_color="#4cc9f0"):
        return {c: (hi_color if c == highlight else base_color) for c in countries}

    peer_abs = peer_data.sort_values("nobel_count", ascending=True)
    sns.barplot(
        data=peer_abs,
        x="nobel_count",
        y="country",
        hue="country",
        dodge=False,
        legend=False,
        ax=axes[0],
        palette=make_palette(peer_abs["country"]),
    )
    axes[0].set_title("Total Nobel Prizes", color="white", fontsize=13)
    axes[0].set_xlabel("Absolute Count", color="white")
    axes[0].set_ylabel("")
    for container in axes[0].containers:
        axes[0].bar_label(container, fmt="%d", color="white", padding=3)

    peer_pop = peer_data.sort_values("prizes_per_100m", ascending=True)
    sns.barplot(
        data=peer_pop,
        x="prizes_per_100m",
        y="country",
        hue="country",
        dodge=False,
        legend=False,
        ax=axes[1],
        palette=make_palette(peer_pop["country"]),
    )
    axes[1].set_title("Prizes per 100M People", color="white", fontsize=13)
    axes[1].set_xlabel("Per 100M Population", color="white")
    axes[1].set_ylabel("")
    for container in axes[1].containers:
        axes[1].bar_label(container, fmt="%.1f", color="white", padding=3)

    peer_gdp = peer_data.sort_values("prizes_per_trillion_gdp", ascending=True)
    sns.barplot(
        data=peer_gdp,
        x="prizes_per_trillion_gdp",
        y="country",
        hue="country",
        dodge=False,
        legend=False,
        ax=axes[2],
        palette=make_palette(peer_gdp["country"]),
    )
    axes[2].set_title("Prizes per Trillion USD GDP", color="white", fontsize=13)
    axes[2].set_xlabel("Per Trillion USD", color="white")
    axes[2].set_ylabel("")
    for container in axes[2].containers:
        axes[2].bar_label(container, fmt="%.1f", color="white", padding=3)

    fig.suptitle("India's Reality Check - Three Ways of Measuring the Same Failure", fontsize=16, color="white")
    fig.tight_layout()
    return fig


def plot_key_findings():
    fig, ax = plt.subplots(figsize=(14, 8), facecolor="#0e1117")
    ax.set_facecolor("#0e1117")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, len(KEY_FINDINGS) + 0.5)
    ax.axis("off")

    colors = ["#4cc9f0", "#ffae00", "#80ed99", "#4cc9f0", "#ff4d6d", "#ff4d6d"]
    for i, (finding, color) in enumerate(zip(reversed(KEY_FINDINGS), colors)):
        y = i + 0.5
        circle = plt.Circle((0.4, y + 0.25), 0.28, color=color, zorder=3)
        ax.add_patch(circle)
        ax.text(
            0.4,
            y + 0.25,
            str(len(KEY_FINDINGS) - i),
            ha="center",
            va="center",
            color="#0e1117",
            fontsize=11,
            fontweight="bold",
            zorder=4,
        )
        ax.text(9.6, y + 0.45, finding["metric"], ha="right", va="center", color=color, fontsize=11, fontweight="bold")
        ax.text(0.9, y + 0.52, finding["finding"], ha="left", va="center", color="white", fontsize=12, fontweight="bold")
        ax.text(0.9, y + 0.15, finding["detail"], ha="left", va="center", color="#8b949e", fontsize=9.5)
        ax.axhline(y=y, color="#21262d", linewidth=0.8, alpha=0.8)

    ax.set_title("The Geography of Brilliance - 6 Key Findings", fontsize=16, color="white", fontweight="bold", pad=20)
    fig.tight_layout()
    return fig
