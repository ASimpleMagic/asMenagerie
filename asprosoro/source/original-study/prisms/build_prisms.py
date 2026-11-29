#!/usr/bin/env python3
"""Build the two photo-informed ProSoRo prism surfaces in millimetres."""

from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import struct


HEIGHT_MM = 40.0
CORNER_RADIUS_MM = 20.0
SIDE_Z_MM = (0.0, 2.0, 6.0, 10.0, 14.0, 18.0, 22.0, 26.0, 30.0, 34.0, 38.0, HEIGHT_MM)
CAP_RADII = (0.35, 0.70)
TARGET_SIDE_EDGE_MM = 4.25
VARIANTS = {"octagonal_prism": 8, "quadrangular_prism": 4}


def section(sides):
    """Sample a regular polygon with flats parallel to both coordinate axes."""
    angles = [(2 * i + 1) * math.pi / sides for i in range(sides)]
    corners = [(CORNER_RADIUS_MM * math.cos(t), CORNER_RADIUS_MM * math.sin(t)) for t in angles]
    segments = math.ceil(math.dist(corners[0], corners[1]) / TARGET_SIDE_EDGE_MM)
    return [
        (x + (next_x - x) * i / segments, y + (next_y - y) * i / segments)
        for (x, y), (next_x, next_y) in zip(corners, corners[1:] + corners[:1])
        for i in range(segments)
    ]


def make_surface(sides):
    perimeter = section(sides)
    vertices = []
    faces = []

    def ring(z, radius=1.0):
        first = len(vertices)
        vertices.extend((radius * x, radius * y, z) for x, y in perimeter)
        return list(range(first, len(vertices)))

    def join(outer, inner):
        for i in range(len(outer)):
            j = (i + 1) % len(outer)
            faces.append((outer[i], outer[j], inner[j]))
            faces.append((outer[i], inner[j], inner[i]))

    def cap(z, boundary, up):
        first_face = len(faces)
        outer = boundary
        for radius in reversed(CAP_RADII):
            inner = ring(z, radius)
            join(outer, inner)
            outer = inner
        center = len(vertices)
        vertices.append((0.0, 0.0, z))
        faces.extend((a, b, center) for a, b in zip(outer, outer[1:] + outer[:1]))
        if not up:
            faces[first_face:] = [(a, c, b) for a, b, c in faces[first_face:]]

    rings = [ring(z) for z in SIDE_Z_MM]
    for lower, upper in zip(rings, rings[1:]):
        join(lower, upper)
    cap(0.0, rings[0], up=False)
    cap(HEIGHT_MM, rings[-1], up=True)
    return vertices, faces


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def face_normal(a, b, c):
    ab = tuple(j - i for i, j in zip(a, b))
    ac = tuple(j - i for i, j in zip(a, c))
    normal = cross(ab, ac)
    length = math.dist(normal, (0.0, 0.0, 0.0))
    if length == 0:
        raise ValueError("Degenerate surface triangle")
    return tuple(x / length for x in normal)


def verify_surface(vertices, faces, sides):
    directed_edges = Counter()
    adjacency = defaultdict(set)
    signed_volume = 0.0
    for i, j, k in faces:
        a, b, c = vertices[i], vertices[j], vertices[k]
        face_normal(a, b, c)
        signed_volume += sum(x * y for x, y in zip(a, cross(b, c))) / 6
        for start, end in ((i, j), (j, k), (k, i)):
            directed_edges[start, end] += 1
            adjacency[start].add(end)
    if any(count != 1 or directed_edges[end, start] != 1 for (start, end), count in directed_edges.items()):
        raise ValueError("Every edge must join two oppositely oriented triangles")
    stack = [0]
    visited = {0}
    while stack:
        unvisited = adjacency[stack.pop()] - visited
        visited.update(unvisited)
        stack.extend(unvisited)
    if len(visited) != len(vertices):
        raise ValueError("Surface must have a single connected component")
    edge_count = len(directed_edges) // 2
    if len(vertices) - edge_count + len(faces) != 2:
        raise ValueError("Surface must bound a solid prism")
    expected_volume = HEIGHT_MM * sides * CORNER_RADIUS_MM ** 2 * math.sin(2 * math.pi / sides) / 2
    if not math.isclose(signed_volume, expected_volume, rel_tol=1e-6):
        raise ValueError("Surface orientation or volume does not match the analytic prism")
    return signed_volume


def export_stl(destination, name, vertices, faces):
    header = f"ProSoRo {name}; source-informed reconstruction; millimetres".encode().ljust(80, b"\0")
    with destination.open("wb") as mesh:
        mesh.write(header)
        mesh.write(struct.pack("<I", len(faces)))
        for i, j, k in faces:
            a, b, c = vertices[i], vertices[j], vertices[k]
            mesh.write(struct.pack("<12fH", *face_normal(a, b, c), *a, *b, *c, 0))


def main():
    output = Path(__file__).resolve().parent
    models = {}
    for name, sides in VARIANTS.items():
        vertices, faces = make_surface(sides)
        vertices = [struct.unpack("<3f", struct.pack("<3f", *vertex)) for vertex in vertices]
        signed_volume = verify_surface(vertices, faces, sides)
        destination = output / f"{name}.stl"
        export_stl(destination, name, vertices, faces)
        models[name] = {
            "file": destination.name,
            "status": "source-informed reconstruction",
            "units": "mm",
            "axis": "Z up",
            "polygon_sides": sides,
            "height_mm": HEIGHT_MM,
            "across_corners_mm": 2 * CORNER_RADIUS_MM,
            "across_flats_mm": 2 * CORNER_RADIUS_MM * math.cos(math.pi / sides),
            "fixed_band_z_mm": [0.0, 2.0],
            "driven_band_z_mm": [38.0, HEIGHT_MM],
            "vertices": len(vertices),
            "triangles": len(faces),
            "signed_volume_mm3": signed_volume,
            "sha256": hashlib.sha256(destination.read_bytes()).hexdigest(),
        }
    (output / "surface-models.json").write_text(json.dumps(models, indent=2) + "\n")


if __name__ == "__main__":
    main()
