# ============================================================
# 18 CHART TYPES IN PYTHON (matplotlib only)
# Reference file — each block explains + draws one chart
# Run with:  python charts_reference.py
# ============================================================

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches
import matplotlib.cm as cm
import matplotlib.colors as mcolors

# ------------------------------------------------------------
# 1. LINE CHART
# Connects points with a line — best for trends over time.
# ------------------------------------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [100, 120, 90, 140, 160, 130]

plt.figure(figsize=(8, 6))
plt.plot(months, sales, marker='o', color='blue', linestyle='-')
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.legend(["Sales"])
plt.savefig("line_chart.png")
plt.show()

# ------------------------------------------------------------
# 2. PIE CHART
# Shows parts of a whole as slices. Keep categories ≤ 5.
# ------------------------------------------------------------
activities = ["Sleep", "Study", "Eat", "Play"]
hours = [8, 6, 3, 7]

plt.figure(figsize=(8, 6))
plt.pie(hours, labels=activities, autopct='%1.1f%%', startangle=90,
        colors=['blue', 'green', 'orange', 'red'])
plt.title("Daily Activities")
plt.savefig("pie_chart.png")
plt.show()

# ------------------------------------------------------------
# 3. SCATTER PLOT
# Plots points on two axes — shows relationship/correlation.
# ------------------------------------------------------------
hours_studied = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [40, 50, 55, 65, 70, 78, 85, 92]

plt.figure(figsize=(8, 6))
plt.scatter(hours_studied, marks, color='blue')
plt.title("Hours Studied vs Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.grid(True)
plt.savefig("scatter_plot.png")
plt.show()

# ------------------------------------------------------------
# 4. HISTOGRAM
# Groups numbers into bins and counts how many fall in each.
# ------------------------------------------------------------
marks = [45, 50, 55, 60, 62, 65, 67, 70, 72, 75, 78, 80, 85, 88, 90, 92, 95]

plt.figure(figsize=(8, 6))
plt.hist(marks, bins=5, color='green', edgecolor='black')
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.show()

# ------------------------------------------------------------
# 5. BOX PLOT
# Shows median, quartiles, and outliers for each group.
# NOTE: on matplotlib 3.11 use tick_labels= (not labels=)
# ------------------------------------------------------------
data = [[50, 60, 70, 80, 90],
        [40, 55, 65, 75, 85],
        [60, 65, 70, 75, 80]]

plt.figure(figsize=(8, 6))
plt.boxplot(data, tick_labels=["Class A", "Class B", "Class C"])
plt.title("Marks Distribution by Class")
plt.xlabel("Classes")
plt.ylabel("Marks")
plt.grid(True)
plt.savefig("box_plot.png")
plt.show()

# ------------------------------------------------------------
# 6. AREA CHART
# Like a line chart but the area below is filled.
# ------------------------------------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [100, 120, 90, 140, 160, 130]

plt.figure(figsize=(8, 6))
plt.fill_between(months, sales, color='skyblue', alpha=0.6)
plt.plot(months, sales, color='blue', marker='o')
plt.title("Monthly Sales (Area)")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.savefig("area_chart.png")
plt.show()

# ------------------------------------------------------------
# 7. STACKED BAR CHART
# Bars split into segments — shows totals + composition.
# ------------------------------------------------------------
students = ["Peter", "Alice", "John", "Mary"]
math = [80, 90, 70, 85]
science = [75, 85, 65, 80]

plt.figure(figsize=(8, 6))
plt.bar(students, math, label="Math", color='blue')
plt.bar(students, science, bottom=math, label="Science", color='green')
plt.title("Student Marks - Math vs Science")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.savefig("stacked_bar_chart.png")
plt.show()

# ------------------------------------------------------------
# 8. BUBBLE CHART
# Scatter plot where a 3rd variable sets bubble size.
# ------------------------------------------------------------
hours_studied = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [40, 50, 55, 65, 70, 78, 85, 92]
class_size = [10, 20, 30, 40, 50, 60, 70, 80]

plt.figure(figsize=(8, 6))
plt.scatter(hours_studied, marks, s=class_size, color='purple', alpha=0.5)
plt.title("Hours Studied vs Marks (bubble = class size)")
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.grid(True)
plt.savefig("bubble_chart.png")
plt.show()

# ------------------------------------------------------------
# 9. HEATMAP
# Colour-coded grid — darker/lighter = higher/lower value.
# ------------------------------------------------------------
data = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

plt.figure(figsize=(8, 6))
plt.imshow(data, cmap='viridis')
plt.colorbar(label='Value')
plt.xticks(range(3), ["A", "B", "C"])
plt.yticks(range(3), ["X", "Y", "Z"])
plt.title("Sample Heatmap")
plt.savefig("heatmap.png")
plt.show()

# ------------------------------------------------------------
# 10. VIOLIN PLOT
# Box plot + distribution shape. Wider = more data there.
# ------------------------------------------------------------
data = [[50, 60, 70, 80, 90],
        [40, 55, 65, 75, 85],
        [60, 65, 70, 75, 80]]

plt.figure(figsize=(8, 6))
plt.violinplot(data, showmeans=True, showmedians=True)
plt.title("Marks Distribution (Violin)")
plt.xlabel("Classes")
plt.ylabel("Marks")
plt.xticks([1, 2, 3], ["Class A", "Class B", "Class C"])
plt.savefig("violin_plot.png")
plt.show()

# ------------------------------------------------------------
# 11. RADAR CHART
# Multi-axis chart on a circle — one spoke per variable.
# ------------------------------------------------------------
labels = ["Speed", "Power", "Accuracy", "Stamina", "IQ"]
values = [4, 3, 5, 2, 4]
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
values += values[:1]
angles += angles[:1]

fig, ax = plt.subplots(figsize=(8, 6), subplot_kw={"polar": True})
ax.plot(angles, values, 'o-', color='blue')
ax.fill(angles, values, color='blue', alpha=0.3)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(labels)
ax.set_title("Player Skill Radar")
plt.savefig("radar_chart.png")
plt.show()

# ------------------------------------------------------------
# 12. TREEMAP
# Rectangles whose area = value. Pure matplotlib (no squarify).
# ------------------------------------------------------------
sizes = [40, 30, 20, 10]
labels = ["A", "B", "C", "D"]
colors = ['blue', 'green', 'orange', 'red']

fig, ax = plt.subplots(figsize=(8, 6))
x = 0
total = sum(sizes)
for size, label, color in zip(sizes, labels, colors):
    width = size / total
    ax.add_patch(patches.Rectangle((x, 0), width, 1, color=color, alpha=0.8))
    ax.text(x + width / 2, 0.5, label, ha='center', va='center',
            fontsize=14, color='white', fontweight='bold')
    x += width
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
ax.axis('off')
plt.title("Sample Treemap")
plt.savefig("treemap.png")
plt.show()

# ------------------------------------------------------------
# 13. WATERFALL CHART
# Bars walking from a start value to an end value via +/-
# ------------------------------------------------------------
steps = ["Start", "Sales", "Cost", "Tax", "End"]
values = [100, 40, -30, -10, 0]
cumulative = [0, 100, 140, 110, 100]

plt.figure(figsize=(8, 6))
for i in range(len(steps)):
    color = 'green' if values[i] >= 0 else 'red'
    plt.bar(steps[i], values[i], bottom=cumulative[i], color=color)
plt.title("Profit Waterfall")
plt.xlabel("Steps")
plt.ylabel("Value")
plt.axhline(0, color='black')
plt.savefig("waterfall_chart.png")
plt.show()

# ------------------------------------------------------------
# 14. GANTT CHART
# Horizontal bars showing tasks and their duration.
# ------------------------------------------------------------
tasks = ["Design", "Code", "Test", "Deploy"]
start = [0, 4, 14, 19]
duration = [4, 10, 5, 5]

plt.figure(figsize=(8, 6))
plt.barh(tasks, duration, left=start, color=['blue', 'green', 'orange', 'red'])
plt.title("Project Schedule (Gantt)")
plt.xlabel("Days")
plt.ylabel("Tasks")
plt.savefig("gantt_chart.png")
plt.show()

# ------------------------------------------------------------
# 15. CANDLESTICK CHART
# OHLC per day: wick = high/low, body = open/close.
# ------------------------------------------------------------
days = [1, 2, 3, 4, 5]
opens = [100, 102, 101, 105, 104]
closes = [102, 101, 105, 104, 108]
highs = [103, 104, 106, 107, 109]
lows = [99, 100, 100, 103, 103]

plt.figure(figsize=(8, 6))
for i in range(len(days)):
    color = 'green' if closes[i] >= opens[i] else 'red'
    plt.plot([days[i], days[i]], [lows[i], highs[i]], color='black')
    plt.bar(days[i], abs(closes[i] - opens[i]),
            bottom=min(opens[i], closes[i]), color=color, width=0.3)
plt.title("Stock Price (Candlestick)")
plt.xlabel("Day")
plt.ylabel("Price")
plt.savefig("candlestick_chart.png")
plt.show()

# ------------------------------------------------------------
# 16. FUNNEL CHART
# Horizontal bars that narrow — stages in a pipeline.
# ------------------------------------------------------------
stages = ["Visitors", "Signups", "Trials", "Purchases"]
values = [1000, 400, 150, 50]

plt.figure(figsize=(8, 6))
plt.barh(stages[::-1], values[::-1], color=['blue', 'green', 'orange', 'red'])
plt.title("Marketing Funnel")
plt.xlabel("Count")
plt.ylabel("Stages")
plt.savefig("funnel_chart.png")
plt.show()

# ------------------------------------------------------------
# 17. SUNBURST CHART
# Nested pie — inner ring = categories, outer = sub-categories.
# ------------------------------------------------------------
labels = ["A", "B", "C", "D"]
sizes = [40, 30, 20, 10]
outer_labels = ["A1", "A2", "B1", "C1", "D1"]
outer_sizes = [25, 15, 30, 20, 10]

fig, ax = plt.subplots(figsize=(8, 6))
ax.pie(sizes, radius=1, labels=labels,
       colors=['blue', 'green', 'orange', 'red'],
       wedgeprops=dict(width=0.3, edgecolor='w'))
ax.pie(outer_sizes, radius=0.7, labels=outer_labels,
       colors=['lightblue', 'lightgreen', 'yellow', 'pink', 'gray'],
       wedgeprops=dict(width=0.3, edgecolor='w'))
plt.title("Sample Sunburst")
plt.savefig("sunburst_chart.png")
plt.show()

# ------------------------------------------------------------
# 18. CHOROPLETH MAP
# Real maps need geopandas/plotly. This is the matplotlib
# equivalent: values shown by colour intensity per region.
# ------------------------------------------------------------
countries = ["USA", "Canada", "Brazil", "India", "Australia"]
values = [30, 20, 15, 45, 25]

norm = mcolors.Normalize(vmin=min(values), vmax=max(values))
colors = cm.viridis(norm(values))

plt.figure(figsize=(8, 6))
plt.bar(countries, values, color=colors)
plt.title("Choropleth-style Value by Country")
plt.xlabel("Country")
plt.ylabel("Value")
plt.savefig("choropleth_map.png")
plt.show()