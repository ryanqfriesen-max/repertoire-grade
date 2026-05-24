"""
visualization.py — Plotting utilities for pitch analysis.

TrackMan-style movement plots, arsenal summaries, and league-comp visualizations.
"""

import matplotlib.pyplot as plt
from .features import to_arm_side, induced_vertical_break_in


# Pitch type color conventions, loosely matching public scouting standards
PITCH_COLORS = {
    'FF': '#d62728',   # red — four-seam fastball
    'SI': '#ff7f0e',   # orange — sinker / two-seam
    'FC': '#8c564b',   # brown — cutter
    'SL': '#ffd700',   # gold — slider
    'ST': '#ffeb3b',   # bright yellow — sweeper
    'CU': '#1f77b4',   # blue — curveball
    'KC': '#17becf',   # cyan — knuckle curve
    'CH': '#2ca02c',   # green — changeup
    'FS': '#9467bd',   # purple — splitter
}


def movement_plot(df, title=None, ax=None):
    """
    TrackMan-style pitch movement plot from the catcher's perspective.

    X-axis: horizontal break (arm-side positive, glove-side negative)
    Y-axis: induced vertical break (ride positive, drop negative)
    Colored by pitch type using PITCH_COLORS convention.

    Parameters
    ----------
    df : pd.DataFrame
        Statcast pitch data with pfx_x, pfx_z, pitch_type, p_throws columns.
    title : str, optional
        Plot title. If None, uses 'Pitch Movement Profile'.
    ax : matplotlib.axes.Axes, optional
        Existing axes to plot on. If None, creates a new figure.

    Returns
    -------
    matplotlib.axes.Axes
        The axes the plot was drawn on.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(9, 9))

    h_break = to_arm_side(df['pfx_x'], df['p_throws'])
    v_break = induced_vertical_break_in(df['pfx_z'])

    for pitch_type in df['pitch_type'].dropna().unique():
        mask = df['pitch_type'] == pitch_type
        ax.scatter(
            h_break[mask], v_break[mask],
            c=PITCH_COLORS.get(pitch_type, 'gray'),
            label=pitch_type,
            alpha=0.65, edgecolors='black', linewidths=0.5, s=60,
        )

    ax.axhline(0, color='gray', linewidth=0.8, alpha=0.5)
    ax.axvline(0, color='gray', linewidth=0.8, alpha=0.5)

    ax.set_xlim(-25, 25)
    ax.set_ylim(-25, 25)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3, linestyle='--')

    ax.set_xlabel('Horizontal Break (in)  ←  glove side                arm side  →')
    ax.set_ylabel('Induced Vertical Break (in)  ←  drop                ride  →')
    ax.set_title(title if title else 'Pitch Movement Profile')
    ax.legend(loc='upper left', frameon=True, title='Pitch Type')

    return ax