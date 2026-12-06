"""All rulebook numbers live here. Change them only at the Sunday review."""
import os

BANKROLL_START = 5000.0
STAKE_STD = 0.05          # standard bet: 5% of Monday bankroll
STAKE_MAX = 0.10          # top tier only
STAKE_MULTI = 0.05        # 2-leg multi
TOP_TIER_EDGE = 0.08
MIN_EDGE = 0.03          # on the v2 70/30 blend this is far stricter than v1's 3%
ODDS_MIN, ODDS_MAX = 1.30, 1.60
DAY_STOP = 500.0
WEEK_STOP = 1000.0
MAX_BETS_DAY = 4
DRAWDOWN_FLOOR = 3500.0
MIN_STAKE = 50.0
# Shrink the model toward the bookie's own price: small samples overstate edges.
MARKET_WEIGHT = 0.7      # v2: 70% market, 30% model (v1 was 50/50 and overconfident)
ALT_MARGIN = 0.06        # assumed bookie margin on alternate lines
# Update runs re-check earlier picks. Small price moves don't cancel a pick:
KEEP_PRICE_DROP = 0.05   # keep if the best price is no more than 5c below the original
KEEP_MIN_EDGE = 0.01     # ...and the recalculated edge is still at least 1%

BOOKS = {"sportsbet": "Sportsbet", "neds": "Neds", "tab": "TAB"}
# stat -> (main market, alt market, ESPN gamelog label, ESPN box key)
STATS = {
    "pts": ("player_points", "player_points_alternate", "PTS", "points"),
    "reb": ("player_rebounds", "player_rebounds_alternate", "REB", "rebounds"),
    "ast": ("player_assists", "player_assists_alternate", "AST", "assists"),
}
STAT_NAME = {"pts": "pts", "reb": "reb", "ast": "ast"}

SEASON_END_SKIP = "2027-03-29"   # skip the last few weeks of the regular season
BLOWOUT_SPREAD = 10.0            # v2: was 12.5. Skip games with a spread this big or bigger
MIN_GAMES = 6                    # need this many games this season
SLATE_HOURS = 16                 # games tipping within this many hours count as today's slate

TZ = "Australia/Sydney"
DRY_RUN = os.environ.get("DRY_RUN", "true").strip().lower() != "false"
ODDS_KEY = os.environ.get("ODDS_API_KEY", "")
TG_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
TG_CHAT = os.environ.get("TELEGRAM_CHAT_ID", "")
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

# ---- v2 filters (from the 6 Dec analysis of 183 v1 picks) ----
MODEL_VERSION = "v2"
MIN_EXP_MIN = 22.0       # skip players averaging under 22 min over their last 10
MAX_MIN_SD = 6.0         # skip players whose minutes swing more than +/-6 over their last 10
STARTER_MIN = 28.0       # players averaging 28+ min count as starters: no points props for them
MAX_STEPS_BELOW = 1      # only the main line or one line below it
TAB_PREMIUM = 0.03       # take TAB only when it beats Sportsbet/Neds by 3c+ (and never TAB-only)
HOT_CAP = 0.10           # recent hit rate counts at most 10 pts above the season hit rate
ENABLE_MULTI = False     # v1 multis returned -10%
