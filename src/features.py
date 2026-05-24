"""
features.py — Pitch shape calculations and unit conversions.

Functions for converting Statcast's raw pitch metrics into the
arm-side-positive, inch-based conventions used in scouting and TrackMan reports.
"""

import pandas as pd


def to_arm_side(pfx_x_ft, p_throws):
    """
    Convert raw Statcast pfx_x (feet, catcher-perspective) to arm-side-positive
    horizontal break (inches).

    Statcast pfx_x is measured from the catcher's POV: positive = third-base side.
    For a RHP, arm-side run is toward first base, which is NEGATIVE pfx_x.
    For a LHP, arm-side run is toward third base, which is POSITIVE pfx_x.

    This function flips RHP values so that, for ANY pitcher, positive output
    means arm-side, negative means glove-side. Apples-to-apples across handedness.

    Parameters
    ----------
    pfx_x_ft : float or pd.Series
        Raw Statcast pfx_x in feet.
    p_throws : str or pd.Series
        Pitcher handedness ('R' or 'L').

    Returns
    -------
    float or pd.Series
        Horizontal break in inches, arm-side-positive.
    """
    if isinstance(p_throws, pd.Series):
        sign = p_throws.map({'R': -1, 'L': 1})
    else:
        sign = -1 if p_throws == 'R' else 1
    return pfx_x_ft * 12 * sign


def induced_vertical_break_in(pfx_z_ft):
    """
    Convert raw Statcast pfx_z (feet) to induced vertical break (inches).

    Positive = ride (pitch drops less than gravity alone would predict).
    Negative = drop (pitch drops more than a spinless ball would).
    """
    return pfx_z_ft * 12


def release_height_in(release_pos_z_ft):
    """Convert release height from feet to inches."""
    return release_pos_z_ft * 12


def format_height_ft_in(height_in):
    """Format a height in inches as a feet-and-inches string, e.g. 5'4.9\"."""
    import math
    if height_in is None or (isinstance(height_in, float) and math.isnan(height_in)):
        return "—"
    feet = int(height_in // 12)
    inches = height_in - feet * 12
    return f"{feet}' {inches:.1f}\""


def add_display_columns(df):
    """
    Add display-friendly derived columns to a pitch DataFrame.

    Operates on a copy — does NOT modify the input. Adds:
      - horizontal_break_in  (arm-side-positive)
      - vertical_break_in    (induced)
      - release_height_in
      - release_height_str   (formatted as feet-inches)

    Parameters
    ----------
    df : pd.DataFrame
        Statcast pitch data. Must contain pfx_x, pfx_z, release_pos_z, p_throws.

    Returns
    -------
    pd.DataFrame
        Copy of df with derived columns added.
    """
    out = df.copy()
    out['horizontal_break_in'] = to_arm_side(out['pfx_x'], out['p_throws'])
    out['vertical_break_in'] = induced_vertical_break_in(out['pfx_z'])
    out['release_height_in'] = release_height_in(out['release_pos_z'])
    out['release_height_str'] = out['release_height_in'].apply(format_height_ft_in)
    return out


def summarize_arsenal(df, sort_by='N'):
    """
    Per-pitch-type summary of a pitcher's arsenal.

    Computes average velocity, horizontal break (arm-side-positive),
    induced vertical break, and release height for each pitch type.
    Output is sorted by usage (descending by default).

    Parameters
    ----------
    df : pd.DataFrame
        Statcast pitch data for a single pitcher.
    sort_by : str, default 'N'
        Column to sort the output by.

    Returns
    -------
    pd.DataFrame
        One row per pitch type with summary columns.
    """
    # Drop rows missing any of the physical metrics we need to summarize
    work = df.dropna(subset=['release_speed', 'pfx_x', 'pfx_z', 'release_pos_z', 'p_throws'])
    work = add_display_columns(work)

    arsenal = work.groupby('pitch_type').agg(
        N=('release_speed', 'count'),
        Velocity=('release_speed', 'mean'),
        H_Break=('horizontal_break_in', 'mean'),
        V_Break=('vertical_break_in', 'mean'),
        Release_Height_in=('release_height_in', 'mean'),
    ).round(1)

    arsenal['Release Height'] = arsenal['Release_Height_in'].apply(format_height_ft_in)
    arsenal = arsenal.rename(columns={
        'Velocity': 'Velocity (mph)',
        'H_Break': 'Horizontal Break (in)',
        'V_Break': 'Vertical Break (in)',
    })
    arsenal = arsenal.sort_values(sort_by, ascending=False)
    return arsenal[['N', 'Velocity (mph)', 'Horizontal Break (in)', 'Vertical Break (in)', 'Release Height']]