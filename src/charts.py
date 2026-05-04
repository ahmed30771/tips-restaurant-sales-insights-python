import matplotlib.pyplot as plt
import os

def barchart(labels, values, x_label, y_label, title, save_path, figure=(8,5)):
    plt.figure(figsize=figure)
    colors = [
        "#00C853",  # Strong Green
        "#64DD17",  # Light Green
        "#FFD600",  # Yellow
        "#D50000"   # Red
    ]
    bars = plt.bar(labels, values, color=colors, edgecolor='black', linewidth=1.5)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.title(title)
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width()/2 ,
            height + height * 0.012,
            str(height),
            ha='center',
            fontsize=10
        )
    if save_path:
        plt.savefig(os.path.abspath(save_path))
