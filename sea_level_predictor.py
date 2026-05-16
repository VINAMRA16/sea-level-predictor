import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")


    # Create scatter plot
    plt.figure(figsize=(10, 6))

    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])


    # Create first line of best fit
    res = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x1 = list(range(df["Year"].min(), 2051))
    y1 = [res.slope * x + res.intercept for x in x1]
    plt.plot(x1, y1, "r")


    # Create second line of best fit
    df_2000 = df[df["Year"] >= 2000]
    res2 = linregress(df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"])
    x2 = list(range(2000, 2051))
    y2 = [res2.slope * x + res2.intercept for x in x2]
    plt.plot(x2, y2, "green")


    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()