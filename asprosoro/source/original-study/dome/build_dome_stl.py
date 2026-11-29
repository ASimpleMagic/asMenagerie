"""Generate a metric reconstruction of the original ProSoRo Dome surface."""

from pathlib import Path

import numpy as np
import trimesh


OUTPUT = Path(__file__).with_name("dome.stl")
RADIUS_MM = 36.0
HEIGHT_MM = 40.0
ELLIPSOID_HEIGHT_MM = 41.2
SHELL_MM = 3.2
BASE_WALL_MM = 5.0
CROWN_HOLE_RADIUS_MM = 2.5
SLOT_COUNT = 8
SLOT_BOTTOM_MM = 6.6
SLOT_TOP_MM = 35.4
SLOT_HALF_WIDTH = 0.20
SLOT_END_ROUNDING_MM = 3.3
SLOT_CELL = 3
RING_HEIGHTS_MM = np.array(
    [0, 2.5, 4.5, SLOT_BOTTOM_MM, 8.2, 10, 13, 16, 19, 22, 25, 28, 31, 33.8, SLOT_TOP_MM, 37, 38.7, HEIGHT_MM]
)


def ring_angles(height_mm):
    """Align one surface cell in each sector to the oval-ended slot."""
    end_distance = min(height_mm - SLOT_BOTTOM_MM, SLOT_TOP_MM - height_mm)
    if end_distance < 0:
        half_width = SLOT_HALF_WIDTH
    else:
        transition = min(1.0, end_distance / SLOT_END_ROUNDING_MM)
        half_width = max(0.05, SLOT_HALF_WIDTH * np.sqrt(transition * (2.0 - transition)))
    sector = np.array([-0.5, -0.38, -0.275, -half_width, half_width, 0.275, 0.38])
    return 2.0 * np.pi * (np.arange(SLOT_COUNT)[:, None] + sector).ravel() / SLOT_COUNT


def axial_profile():
    """Return outer and inner radii and heights with planar ends on the collar."""
    heights = RING_HEIGHTS_MM
    sine = heights / ELLIPSOID_HEIGHT_MM
    cosine = np.sqrt(1.0 - sine**2)
    thickening = (BASE_WALL_MM - SHELL_MM) * np.maximum(1.0 - heights / SLOT_BOTTOM_MM, 0.0)
    outer = np.column_stack((RADIUS_MM * cosine, heights))
    inner = np.column_stack(((RADIUS_MM - SHELL_MM) * cosine - thickening, heights - SHELL_MM * sine))
    # The reconstructed crown uses a flat drive annulus around the opening.
    outer = np.vstack((outer, [CROWN_HOLE_RADIUS_MM, HEIGHT_MM]))
    inner = np.vstack((inner, [CROWN_HOLE_RADIUS_MM, inner[-1, 1]]))
    return outer, inner


def vertex_grid(profile, angles):
    radii, heights = profile.T
    return np.stack(
        (radii[:, None] * np.cos(angles),
         radii[:, None] * np.sin(angles),
         np.broadcast_to(heights[:, None], angles.shape)),
        axis=-1,
    ).reshape(-1, 3)


def build_mesh():
    outer, inner = axial_profile()
    angles = np.stack([ring_angles(height) for height in outer[:, 1]])
    ring_count, ring_size = angles.shape
    shift = ring_count * ring_size
    vertices = np.vstack((vertex_grid(outer, angles), vertex_grid(inner, angles)))

    midpoints = (RING_HEIGHTS_MM[:-1] + RING_HEIGHTS_MM[1:]) * 0.5
    slot_rows = (midpoints > SLOT_BOTTOM_MM) & (midpoints < SLOT_TOP_MM)
    solid = np.ones((ring_count - 1, ring_size), dtype=bool)
    sector_size = ring_size // SLOT_COUNT
    solid[np.flatnonzero(slot_rows), SLOT_CELL::sector_size] = False
    faces = []
    for row, col in zip(*solid.nonzero()):
        prev_col, next_col = (col - 1) % ring_size, (col + 1) % ring_size
        outer_quad = (
            row * ring_size + col,
            row * ring_size + next_col,
            (row + 1) * ring_size + next_col,
            (row + 1) * ring_size + col,
        )
        inner_quad = tuple(vertex + shift for vertex in outer_quad)
        faces.append(outer_quad)
        faces.append(inner_quad[::-1])
        closed_edges = (
            row == 0 or not solid[row - 1, col],
            not solid[row, next_col],
            row == ring_count - 2 or not solid[row + 1, col],
            not solid[row, prev_col],
        )
        for edge, closed in enumerate(closed_edges):
            if closed:
                start, end = outer_quad[edge], outer_quad[(edge + 1) % 4]
                faces.append((end, start, start + shift, end + shift))

    quads = np.asarray(faces)
    triangles = np.vstack((quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]))
    mesh = trimesh.Trimesh(vertices=vertices, faces=triangles, process=False)
    if (
        not mesh.is_volume
        or mesh.area_faces.min() <= 0
        or len(mesh.split()) != 1
        or mesh.euler_number != -2 * SLOT_COUNT
    ):
        raise ValueError("Expected one oriented shell with eight slots and an open crown.")
    return mesh


if __name__ == "__main__":
    dome = build_mesh()
    dome.export(OUTPUT)
    print(
        f"{OUTPUT.name}: {len(dome.vertices)} vertices, {len(dome.faces)} triangles, "
        f"volume {dome.volume:.0f} mm³, bounds {dome.bounds.tolist()}"
    )
