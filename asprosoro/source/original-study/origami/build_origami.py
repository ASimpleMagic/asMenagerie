"""Reconstruct the ProSoRo Origami silhouette as a closed annular bellows."""

from pathlib import Path

import numpy as np
import trimesh


# (height in mm, outer radius in mm, inner radius in mm, polygon sides, phase in degrees)
# The flanges and two staggered folds follow Fig. 1a,c. Values are reconstruction assumptions.
RINGS = (
    (0.0, 36.0, 20.0, 24, 0.0),
    (3.75, 36.0, 20.0, 24, 0.0),
    (6.0, 34.0, 26.0, 8, 0.0),
    (13.0, 27.0, 22.5, 8, 22.5),
    (20.0, 31.0, 26.5, 8, 0.0),
    (27.0, 27.0, 22.5, 8, 22.5),
    (34.0, 34.0, 26.0, 8, 0.0),
    (36.25, 36.0, 20.0, 24, 0.0),
    (40.0, 36.0, 20.0, 24, 0.0),
)


def ring(vertices, height, radius, count, phase_deg):
    angles = np.arange(count) * 2 * np.pi / count + np.radians(phase_deg)
    start = len(vertices)
    for angle in angles:
        vertices.append((radius * np.cos(angle), radius * np.sin(angle), height))
    return tuple(range(start, start + count))


def strip(first, second, *, reverse=False, second_first=False):
    """Join two azimuth-ordered rings, including transitions in sector count."""
    n, m = len(first), len(second)
    i = j = 0
    while i < n or j < m:
        next_first = (i + 1) * m
        next_second = (j + 1) * n
        take_first = i < n and (
            j == m or next_first < next_second or (next_first == next_second and not second_first)
        )
        if take_first:
            face = first[i % n], first[(i + 1) % n], second[j % m]
            i += 1
        else:
            face = first[i % n], second[(j + 1) % m], second[j % m]
            j += 1
        yield face[::-1] if reverse else face


def build_origami():
    vertices, faces = [], []
    outer, inner = [], []
    for height, outer_radius, inner_radius, count, phase in RINGS:
        outer.append(ring(vertices, height, outer_radius, count, phase))
        inner.append(ring(vertices, height, inner_radius, count, phase))

    for index in range(len(RINGS) - 1):
        # Flip the fold diagonal between adjacent bands.
        second_first = index % 2 == 0
        faces.extend(strip(outer[index], outer[index + 1], second_first=second_first))
        faces.extend(strip(inner[index], inner[index + 1], reverse=True, second_first=second_first))

    # Annular end faces leave the axial bore open while closing the volume boundary.
    faces.extend(strip(outer[0], inner[0], reverse=True))
    faces.extend(strip(outer[-1], inner[-1]))

    mesh = trimesh.Trimesh(vertices=vertices, faces=faces, process=False)
    if not mesh.is_volume or not mesh.is_watertight or len(mesh.split()) != 1:
        raise ValueError("Expected one positively oriented closed Origami surface.")
    if mesh.euler_number != 0:
        raise ValueError("Expected one continuous axial bore through the Origami surface.")
    return mesh


if __name__ == "__main__":
    result = build_origami()
    result.export(Path(__file__).with_name("origami.stl"))
    print(f"{len(result.vertices)} vertices, {len(result.faces)} triangles, {result.volume:.3f} mm³")
