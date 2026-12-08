"""Generate the ideal 1550 nm vortex input for the OpticStudio NSC model."""

import argparse
from pathlib import Path
from struct import pack

import numpy as np


SOURCE_NAME = "Codex_Michelson_1550_LG1_20261207.DAT"


def generate(output_directory: Path) -> Path:
    points_per_axis = 576
    wavelength_mm = 0.00155
    span_mm = 4.0
    ring_radius_mm = 0.52
    axis = (np.arange(points_per_axis) + 0.5 - points_per_axis / 2) * span_mm / points_per_axis
    x, y = np.meshgrid(axis, axis)
    scaled_radius_squared = (x * x + y * y) / ring_radius_mm**2
    intensity = scaled_radius_squared * np.exp(1 - scaled_radius_squared)
    ray_count = points_per_axis**2
    rays = np.zeros((ray_count, 7), dtype="<f4")
    rays[:, 0] = x.ravel()
    rays[:, 1] = y.ravel()
    # A change in the launch z position changes the +Z optical path.
    rays[:, 2] = -(wavelength_mm / (2 * np.pi)) * np.arctan2(y, x).ravel()
    rays[:, 5] = 1.0
    rays[:, 6] = (intensity / intensity.sum()).ravel()

    header = pack(
        "<iI100s7fi13f4i",
        1010, ray_count, b"1550 nm / ideal single vortex / 0.52 mm ring",
        1, 1, 1.55, 0, 0, 0, 0, 4, *([0.0] * 13), 0, 0, 0, 0,
    )
    output_directory.mkdir(parents=True, exist_ok=True)
    output = output_directory / SOURCE_NAME
    with output.open("wb") as stream:
        stream.write(header)
        rays.tofile(stream)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path.cwd())
    args = parser.parse_args()
    print(generate(args.output_dir))
