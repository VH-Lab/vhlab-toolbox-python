import numpy as np


def _polar_axes(ax, style):
    """Return a matplotlib polar axes set up like the MMPOLAR styles used in MATLAB.

    'compass'   : 0 degrees is up and angles increase clockwise
    'cartesian' : 0 degrees is to the right and angles increase counterclockwise
    """
    import matplotlib.pyplot as plt

    if ax is None:
        fig = plt.gcf()
        if fig.axes and getattr(fig.gca(), 'name', '') == 'polar':
            ax = fig.gca()
        else:
            ax = plt.subplot(projection='polar')
    elif getattr(ax, 'name', '') != 'polar':
        raise ValueError('AX must be a matplotlib polar axes.')

    if str(style).lower() == 'compass':
        ax.set_theta_zero_location('N')
        ax.set_theta_direction(-1)
    elif str(style).lower() == 'cartesian':
        ax.set_theta_zero_location('E')
        ax.set_theta_direction(1)
    else:
        raise ValueError("STYLE must be 'compass' or 'cartesian'.")
    return ax


def _decorate(ax, tick_divisor):
    """Grid and tick labels: a tick every 45 degrees of the plot, grey grid lines, no border.

    TICK_DIVISOR is 1 for direction plots and 2 for orientation plots (where
    the plotted angle is twice the orientation).
    """
    gray = 0.67 * np.array([1, 1, 1])
    ticks = np.arange(0, 360, 45)
    labels = ['%g\N{DEGREE SIGN}' % (t / tick_divisor) for t in ticks]
    ax.set_thetagrids(ticks, labels=labels, fontsize=16)
    ax.grid(True, color=gray, linewidth=1, linestyle='-')
    ax.tick_params(labelsize=16)
    ax.spines['polar'].set_visible(False)
