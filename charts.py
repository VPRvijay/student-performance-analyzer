"""Matplotlib six-panel dashboard."""
import matplotlib.pyplot as plt
import pandas as pd
from analysis import SUBJECTS

def make_dashboard(df, output="dashboard.png"):
    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    fig.suptitle("Student Performance Analyzer", fontsize=18, fontweight="bold")
    df.groupby("Department", observed=True).Average.mean().sort_values().plot.bar(ax=axes[0,0], color="#4169a1")
    axes[0,0].set(title="Average marks by department", ylabel="Average mark", xlabel="Department")
    axes[0,1].hist(df.Average,bins=14,color="#54a68b",edgecolor="white"); axes[0,1].set(title="Average mark distribution",xlabel="Average",ylabel="Students")
    axes[0,2].scatter(df.Study_Hours_Per_Week,df.Average,alpha=.65,color="#dc8250"); axes[0,2].set(title="Study hours vs average",xlabel="Study hours/week",ylabel="Average")
    axes[1,0].boxplot([df[s] for s in SUBJECTS],tick_labels=SUBJECTS); axes[1,0].set(title="Marks by subject",ylabel="Marks")
    df.Grade.value_counts().sort_index().plot.pie(ax=axes[1,1],autopct="%1.0f%%",ylabel="",colors=plt.cm.Set3.colors); axes[1,1].set(title="Grade distribution")
    df.groupby("Exam_Date",observed=True).Average.mean().sort_index().plot(ax=axes[1,2],marker="o",color="#7a65a5"); axes[1,2].set(title="Average by exam date",xlabel="Exam date",ylabel="Average")
    for ax in axes.flat: ax.grid(axis="y",alpha=.2); ax.tick_params(axis="x",labelrotation=25)
    fig.tight_layout(rect=[0,0,1,.95]); fig.savefig(output,dpi=180,bbox_inches="tight"); plt.close(fig)
