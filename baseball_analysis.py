# Import the necessary packages
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Aaron Judge's Statcast data
judge = pd.read_csv("https://cdn.finca.ir/project/48/judge.csv")

# Load Giancarlo Stanton's Statcast data
stanton = pd.read_csv("https://cdn.finca.ir/project/48/stanton.csv")

# Display all columns
pd.set_option("display.max_columns", None)


# Custom Functions
def assign_x_coord(row):
    """
    Assign an x-coordinate to Statcast strike-zone numbers.
    Zones 11, 12, 13, and 14 are ignored.
    """
    if row.zone in [1, 4, 7]:
        return 1
    if row.zone in [2, 5, 8]:
        return 2
    if row.zone in [3, 6, 9]:
        return 3
    return None


def assign_y_coord(row):
    """
    Assign a y-coordinate to Statcast strike-zone numbers.
    Zones 11, 12, 13, and 14 are ignored.
    """
    if row.zone in [1, 2, 3]:
        return 3
    if row.zone in [4, 5, 6]:
        return 2
    if row.zone in [7, 8, 9]:
        return 1
    return None


# Display the last five rows of the Aaron Judge dataset
print(judge.tail())

# Compare batted-ball events in 2017
judge_events_2017 = (
    judge.loc[judge["game_year"] == 2017, "events"].value_counts()
)
print("Aaron Judge batted ball event totals, 2017:")
print(judge_events_2017)

stanton_events_2017 = (
    stanton.loc[stanton["game_year"] == 2017, "events"].value_counts()
)
print("\nGiancarlo Stanton batted ball event totals, 2017:")
print(stanton_events_2017)

# Filter to include home runs only
judge_hr = judge.loc[judge["events"] == "home_run"].copy()
stanton_hr = stanton.loc[stanton["events"] == "home_run"].copy()

# Compare launch angle and launch speed for home runs
fig1, ax1 = plt.subplots(ncols=2, figsize=(12, 5), sharex=True, sharey=True)

sns.kdeplot(
    x=judge_hr["launch_angle"],
    y=judge_hr["launch_speed"],
    cmap="Blues",
    fill=True,
    thresh=0,
    ax=ax1[0],
)
ax1[0].set_title("Aaron Judge\nHome Runs, 2015–2017")
ax1[0].set_xlabel("Launch Angle")
ax1[0].set_ylabel("Launch Speed")

sns.kdeplot(
    x=stanton_hr["launch_angle"],
    y=stanton_hr["launch_speed"],
    cmap="Blues",
    fill=True,
    thresh=0,
    ax=ax1[1],
)
ax1[1].set_title("Giancarlo Stanton\nHome Runs, 2015–2017")
ax1[1].set_xlabel("Launch Angle")
ax1[1].set_ylabel("Launch Speed")

fig1.tight_layout()

# Player whose home runs are hit slightly lower and harder
player_hr = "Stanton"

# Compare pitch velocity for home runs
judge_stanton_hr = pd.concat([judge_hr, stanton_hr], ignore_index=True)

plt.figure(figsize=(9, 5))
sns.boxplot(
    x="player_name",
    y="release_speed",
    color="tab:blue",
    data=judge_stanton_hr,
)
plt.title("Pitch Velocity on Home Runs, 2015–2017")
plt.xlabel("Player")
plt.ylabel("Pitch Velocity (mph)")
plt.tight_layout()

# Player who hits home runs off faster pitches (highest median)
player_fast = "Judge"

# Prepare Aaron Judge's home runs in the strike zone
judge_strike_hr = judge_hr.loc[judge_hr["zone"] <= 9].copy()
judge_strike_hr["zone_x"] = judge_strike_hr.apply(assign_x_coord, axis=1)
judge_strike_hr["zone_y"] = judge_strike_hr.apply(assign_y_coord, axis=1)

# Plot Aaron Judge's home run strike zones
plt.figure(figsize=(6, 5))
plt.hist2d(
    judge_strike_hr["zone_x"],
    judge_strike_hr["zone_y"],
    bins=3,
    cmap="Blues",
)
plt.title("Aaron Judge Home Runs on Pitches in the Strike Zone, 2015–2017")
plt.gca().get_xaxis().set_visible(False)
plt.gca().get_yaxis().set_visible(False)
plt.colorbar(label="Counts in Bin")
plt.tight_layout()

# Prepare Giancarlo Stanton's home runs in the strike zone
stanton_strike_hr = stanton_hr.loc[stanton_hr["zone"] <= 9].copy()
stanton_strike_hr["zone_x"] = stanton_strike_hr.apply(assign_x_coord, axis=1)
stanton_strike_hr["zone_y"] = stanton_strike_hr.apply(assign_y_coord, axis=1)

# Plot Giancarlo Stanton's home run strike zones
plt.figure(figsize=(6, 5))
plt.hist2d(
    stanton_strike_hr["zone_x"],
    stanton_strike_hr["zone_y"],
    bins=3,
    cmap="Blues",
)
plt.title(
    "Giancarlo Stanton Home Runs on Pitches in the Strike Zone, 2015–2017"
)
plt.gca().get_xaxis().set_visible(False)
plt.gca().get_yaxis().set_visible(False)
plt.colorbar(label="Counts in Bin")
plt.tight_layout()

# Display all figures
plt.show()
