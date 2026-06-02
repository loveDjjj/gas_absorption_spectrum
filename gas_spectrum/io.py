from pathlib import Path

import numpy as np
import pandas as pd

from gas_spectrum.config import SpectrumConfig


def save_outputs(
    spectrum: dict[str, np.ndarray],
    peaks: dict[str, np.ndarray],
    envelope: np.ndarray,
    config: SpectrumConfig,
) -> None:
    """保存谱线、峰值点和包络数据到 CSV。"""

    output_dir = Path(config.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    pd.DataFrame(
        {
            "Wavelength_um": spectrum["wavelength"],
            "LineByLine_Normalized": spectrum["absorption_norm"],
        }
    ).to_csv(output_dir / f"{config.table_name}_line_by_line_data.csv", index=False)

    pd.DataFrame(
        {
            "Peak_Wavelength_um": peaks["wavelength"],
            "Peak_Wavenumber_cm-1": peaks["wavenumber"],
            "Peak_Normalized_Absorption": peaks["absorption_norm"],
        }
    ).to_csv(output_dir / f"{config.table_name}_line_by_line_peak_points.csv", index=False)

    pd.DataFrame(
        {
            "Wavelength_um": spectrum["wavelength"],
            "Smoothed_Envelope_Normalized": envelope,
        }
    ).to_csv(output_dir / f"{config.table_name}_envelope_data.csv", index=False)
