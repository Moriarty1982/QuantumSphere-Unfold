"""Shared sphere geometry for QAM figures: viewing bases, great circles, bands, arrows.

Two projections are used and kept apart on purpose:
  * ``view_basis(elev, azim)`` + ``circle_pts``/``draw_band``/``draw_line``: the HS bands as great circles
    on a common S^2 (figures of k400/k420);
  * ``state_projection(b_C, b_S, b_3)``: the state sphere of Convention F with b_C up, b_3 towards the viewer
    and b_S sideways (frame figures of 26.11.2026).
"""

import math

import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon


def view_basis(elev, azim):
    """Orthonormal screen basis (right, up, towards viewer) for an orthographic view."""
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    r = np.array([-np.sin(a), np.cos(a), 0.0])
    up = np.cross(d, r)
    return r, up, d


def circle_pts(n, off=0.0, m=721):
    """Points of the circle with normal n, shifted by the angle ``off`` towards n (off = 0: great circle)."""
    a = np.cross(n, [0, 0, 1.0])
    if np.linalg.norm(a) < 1e-6:
        a = np.array([1.0, 0, 0])
    a /= np.linalg.norm(a)
    b = np.cross(n, a)
    t = np.linspace(0, 2 * np.pi, m)
    return math.cos(off) * (np.outer(np.cos(t), a) + np.outer(np.sin(t), b)) + math.sin(off) * n


def draw_band(ax, n, hw, col, basis, z0):
    """A band of half width hw (radians) around the great circle with normal n; back side faded."""
    r, up, d = basis
    p1, p2 = circle_pts(n, hw), circle_pts(n, -hw)
    for k in range(len(p1) - 1):
        quad = np.array([p1[k], p1[k + 1], p2[k + 1], p2[k]])
        front = (quad @ d).mean() > 0
        xy = np.c_[quad @ r, quad @ up]
        ax.add_patch(Polygon(xy, closed=True, fc=col, ec='none', antialiased=False, alpha=0.95 if front else 0.18,
                             zorder=z0 + (3 if front else 0), rasterized=True))


def draw_line(ax, n, col, basis, lw=0.8, alpha=0.7):
    """Front half of the great circle with normal n as a thin line."""
    r, up, d = basis
    p = circle_pts(n)
    f = (p @ d) > 0
    x, y = p @ r, p @ up
    ax.plot(np.where(f, x, np.nan), np.where(f, y, np.nan), color=col, lw=lw, alpha=alpha, zorder=6)


def state_projection(bc, bs, b3, az=np.radians(38), el=np.radians(16)):
    """Orthographic view of the state sphere: b_C up, b_3 towards the viewer, b_S sideways. Returns (x, y, depth)."""
    xw, yw, zw = bs, -b3, bc
    xr = xw * np.cos(az) - yw * np.sin(az)
    yr = xw * np.sin(az) + yw * np.cos(az)
    return xr, zw * np.cos(el) - yr * np.sin(el), -(yr * np.cos(el) + zw * np.sin(el))


def arrow(ax, p, q, color, lw=1.6, style='-|>', ls='-', ms=12, z=5, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, lw=lw, color=color, ls=ls,
                                 zorder=z, connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0))
