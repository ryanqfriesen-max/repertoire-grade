"""
data.py — Statcast data pulling and caching utilities.

Wraps pybaseball calls with disk caching so we don't re-pull the same
data every time we restart a notebook.
"""

from pathlib import Path
import pandas as pd
from pybaseball import statcast, statcast_pitcher, playerid_lookup

# Project root and cache directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / 'data' / 'raw'
RAW_DIR.mkdir(parents=True, exist_ok=True)


def lookup_player(last, first):
    """
    Wrapper for pybaseball.playerid_lookup. Returns a single-row DataFrame.

    Parameters
    ----------
    last : str
        Player's last name (lowercase okay).
    first : str
        Player's first name (lowercase okay).

    Returns
    -------
    pd.DataFrame
        Row(s) matching the lookup with their ID columns.
    """
    return playerid_lookup(last, first)


def get_pitcher_data(player_id, start_dt, end_dt, use_cache=True):
    """
    Pull (and optionally cache) all Statcast data for one pitcher.

    Cached files live in data/raw/ as parquet for speed.
    """
    cache_file = RAW_DIR / f'pitcher_{player_id}_{start_dt}_{end_dt}.parquet'

    if use_cache and cache_file.exists():
        return pd.read_parquet(cache_file)

    df = statcast_pitcher(start_dt=start_dt, end_dt=end_dt, player_id=player_id)
    df.to_parquet(cache_file)
    return df


def get_league_data(start_dt, end_dt, use_cache=True):
    """
    Pull (and optionally cache) league-wide Statcast data.

    Warning: large pulls (3-5 minutes the first time, several hundred MB).
    Re-runs use the cached parquet file.
    """
    cache_file = RAW_DIR / f'league_{start_dt}_{end_dt}.parquet'

    if use_cache and cache_file.exists():
        return pd.read_parquet(cache_file)

    df = statcast(start_dt=start_dt, end_dt=end_dt)
    df.to_parquet(cache_file)
    return df