from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from gas_spectrum.config import SpectrumConfig


def plot_spectrum(
    spectrum: dict[str, np.ndarray],
    peaks: dict[str, np.ndarray],
    envelope: np.ndarray,
    config: SpectrumConfig,
) -> None:
    """绘制归一化吸收谱、筛选峰值和平滑包络。"""

    output_dir = Path(config.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(7, 4.5), dpi=200)
    plt.plot(
        spectrum["wavelength"],
        spectrum["absorption_norm"],
        lw=1.0,
        color="steelblue",
        label="Line-by-line",
    )
    plt.scatter(
        peaks["wavelength"],
        peaks["absorption_norm"],
        color="crimson",
        s=14,
        zorder=5,
        label=(
            f"Peaks > {config.peak_height_threshold:.2f}, "
            f"spacing > {config.min_peak_spacing_um:.2f} um"
        ),
    )
    plt.plot(
        spectrum["wavelength"],
        envelope,
        color="darkgreen",
        lw=2.0,
        label="Smoothed peak envelope",
    )
    plt.fill_between(
        spectrum["wavelength"],
        envelope,
        0,
        color="lightpink",
        alpha=0.35,
        label="Envelope fill",
    )

    plt.xlabel("Wavelength (um)")
    plt.ylabel("Normalized Absorption")
    plt.title(
        f"{config.table_name} Line-by-line Absorption "
        f"({config.wavelength_min_um:g}-{config.wavelength_max_um:g} um)"
    )
    plt.xlim(config.wavelength_min_um, config.wavelength_max_um)
    plt.gca().invert_xaxis()
    plt.legend(frameon=False)
    plt.tight_layout()
    plt.savefig(output_dir / f"{config.table_name}_line_by_line_peaks_envelope.png", dpi=400)
    plt.close()
