import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import numpy as np

months = ['Jan','Feb','Mar','Apr','May','Jun',
          'Jul','Aug','Sep','Oct','Nov','Dec']

sales = [12,14,19,28,38,46,52,49,36,24,16,13]

regions = ['North'] * 6 + ['South'] * 6

df = pd.DataFrame({
    'Month': months,
    'Sales_Units': sales,
    'Region': regions
})

sns.set_theme(style='whitegrid')

x = np.arange(12)
y = np.array(sales)
theta = np.linspace(0, 2*np.pi, 12, endpoint=False)
matrix = y.reshape(3, 4)

charts = [

("1. Bar Plot", lambda a: sns.barplot(data=df, x='Month', y='Sales_Units', ax=a)),

("2. Vertical Bar Chart", lambda a: a.bar(months, y)),

("3. Horizontal Bar Chart", lambda a: a.barh(months, y)),

("4. Line Chart", lambda a: a.plot(months, y, marker='o')),

("5. Scatter Plot", lambda a: a.scatter(months, y)),

("6. Step Plot", lambda a: a.step(months, y)),

("7. Stem Plot", lambda a: a.stem(x, y)),

("8. Area Chart", lambda a: a.fill_between(x, y)),

("9. Stack Plot", lambda a: a.stackplot(x, y, 60-y)),

("10. Pie Chart", lambda a: a.pie(y, labels=months)),

("11. Donut Chart", lambda a: a.pie(y, labels=months, wedgeprops=dict(width=0.4))),

("12. Polar Line Chart", lambda a: a.plot(theta, y, marker='o')),

("13. Polar Bar Chart", lambda a: a.bar(theta, y, width=0.3)),

("14. Lollipop Chart", lambda a: (a.vlines(x, 0, y), a.scatter(x, y))),

("15. Error Bar Chart", lambda a: a.errorbar(months, y, yerr=2, marker='o')),

("16. Bubble Chart", lambda a: a.scatter(x, y, s=y*15)),

("17. Colored Scatter Chart", lambda a: a.scatter(x, y, c=y, cmap='viridis')),

("18. Histogram", lambda a: a.hist(y, bins=6)),

("19. Cumulative Histogram", lambda a: a.hist(y, bins=6, cumulative=True)),

("20. KDE Plot", lambda a: sns.kdeplot(x=y, ax=a)),

("21. ECDF Plot", lambda a: sns.ecdfplot(x=y, ax=a)),

("22. Rug Plot", lambda a: sns.rugplot(x=y, ax=a)),

("23. Box Plot", lambda a: sns.boxplot(data=df, x='Region', y='Sales_Units', ax=a)),

("24. Violin Plot", lambda a: sns.violinplot(data=df, x='Region', y='Sales_Units', ax=a)),

("25. Strip Plot", lambda a: sns.stripplot(data=df, x='Region', y='Sales_Units', ax=a)),

("26. Swarm Plot", lambda a: sns.swarmplot(data=df, x='Region', y='Sales_Units', ax=a)),

("27. Boxen Plot", lambda a: sns.boxenplot(data=df, x='Region', y='Sales_Units', ax=a)),

("28. Point Plot", lambda a: sns.pointplot(data=df, x='Month', y='Sales_Units', ax=a)),

("29. Count Plot", lambda a: sns.countplot(data=df, x='Region', ax=a)),

("30. Heatmap", lambda a: sns.heatmap(matrix, annot=True, cmap='Blues', ax=a)),

("31. Image Plot", lambda a: a.imshow(matrix, cmap='coolwarm', aspect='auto')),

("32. Hexbin Plot", lambda a: a.hexbin(x, y, gridsize=6)),

("33. 2D Histogram", lambda a: a.hist2d(x, y, bins=6)),

("34. Event Plot", lambda a: a.eventplot(y)),

("35. Stairs Plot", lambda a: a.stairs(y, np.arange(13))),

("36. Vertical Lines", lambda a: a.vlines(x, 0, y)),

("37. Horizontal Lines", lambda a: a.hlines(y, 0, 11)),

("38. Stacked Bar Chart", lambda a: a.bar(x, y*0.6) or a.bar(x, y*0.4, bottom=y*0.6)),

("39. Regional Scatter Plot", lambda a: sns.scatterplot(data=df, x='Month', y='Sales_Units', hue='Region', ax=a)),

("40. Seaborn Line Plot", lambda a: sns.lineplot(data=df, x='Month', y='Sales_Units', marker='o', ax=a)),

("41. Seaborn Bar Plot", lambda a: sns.barplot(data=df, x='Month', y='Sales_Units', color='skyblue', ax=a)),

("42. Horizontal Violin Plot", lambda a: sns.violinplot(data=df, x='Sales_Units', y='Region', ax=a)),

("43. Horizontal Box Plot", lambda a: sns.boxplot(data=df, x='Sales_Units', y='Region', ax=a)),

("44. Filled KDE Plot", lambda a: sns.kdeplot(x=y, fill=True, ax=a)),

("45. Step Histogram", lambda a: a.hist(y, bins=6, histtype='step')),

("46. Polar Scatter Plot", lambda a: a.scatter(theta, y)),

("47. Colored Bar Chart", lambda a: a.bar(months, y, color=plt.cm.Blues(y/60))),

("48. Horizontal Lollipop", lambda a: (a.hlines(months, 0, y), a.scatter(y, months))),

("49. Step Area Chart", lambda a: a.fill_between(x, y, step='mid', alpha=0.5)),

("50. Annotated Line Chart", lambda a: (a.plot(months, y, marker='o'), [a.annotate(str(v), (i,v)) for i,v in enumerate(y)]))

]

for title, chart in charts:

    if 'Polar' in title:
        fig = plt.figure(figsize=(8,5))
        ax = fig.add_subplot(111, projection='polar')
    else:
        fig, ax = plt.subplots(figsize=(9,5))

    chart(ax)

    ax.set_title(title, fontsize=13, fontweight='bold')

    if 'Polar' not in title:
        plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()