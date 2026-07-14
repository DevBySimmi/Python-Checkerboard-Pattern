import numpy as np
import matplotlib.pyplot as plt

def check_board_pattern(n, m,
                        color1="#000000",
                        color2="#FFD700",
                        save=False):

    # Create checkerboard
    checkerboard = np.indices((n, m)).sum(axis=0) % 2

    fig, ax = plt.subplots(figsize=(8, 8))

    # Custom color map
    from matplotlib.colors import ListedColormap
    cmap = ListedColormap([color1, color2])

    ax.imshow(checkerboard, cmap=cmap)

    # Draw grid lines
    ax.set_xticks(np.arange(-0.5, m, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, n, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)

    # Hide tick labels
    ax.set_xticks([])
    ax.set_yticks([])

    # Title
    ax.set_title(f"Checkerboard Pattern ({n}×{m})",
                 fontsize=20,
                 weight="bold")

    # Border
    for spine in ax.spines.values():
        spine.set_color("black")
        spine.set_linewidth(3)

    # Save image
    if save:
        plt.savefig("checkerboard.png", dpi=300)

    plt.show()


if __name__ == "__main__":
    check_board_pattern(
        n=8,
        m=8,
        color1="black",
        color2="gold",
        save=True
    )