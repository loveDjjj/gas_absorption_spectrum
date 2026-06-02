from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(frozen=True)
class SpectrumConfig:
    """程序运行所需的全部配置。

    注意：用户在 YAML 中配置的是波长范围，单位为 um；HAPI 计算时使用波数，
    单位为 cm-1，因此 omega_min / omega_max 是由波长范围自动换算得到的。
    """

    db_dir: str
    table_name: str
    molecule_id: int
    isotopologue_id: int
    wavelength_min_um: float
    wavelength_max_um: float
    omega_step: float
    temperature: float
    pressure: float
    peak_height_threshold: float
    min_peak_spacing_um: float
    envelope_smooth_window: int
    envelope_smooth_polyorder: int
    output_dir: str

    @property
    def omega_min(self) -> float:
        return 1e4 / self.wavelength_max_um

    @property
    def omega_max(self) -> float:
        return 1e4 / self.wavelength_min_um


def load_config(path: str | Path) -> SpectrumConfig:
    """读取 YAML 配置并转换为强类型配置对象。"""

    with open(path, "r", encoding="utf-8") as file:
        raw = yaml.safe_load(file)

    return SpectrumConfig(
        db_dir=raw["hitran"]["db_dir"],
        table_name=raw["hitran"]["table_name"],
        molecule_id=raw["hitran"]["molecule_id"],
        isotopologue_id=raw["hitran"]["isotopologue_id"],
        wavelength_min_um=raw["range"]["wavelength_min_um"],
        wavelength_max_um=raw["range"]["wavelength_max_um"],
        omega_step=raw["range"]["omega_step"],
        temperature=raw["environment"]["temperature"],
        pressure=raw["environment"]["pressure"],
        peak_height_threshold=raw["peaks"]["height_threshold"],
        min_peak_spacing_um=raw["peaks"]["min_spacing_um"],
        envelope_smooth_window=raw["envelope"]["smooth_window"],
        envelope_smooth_polyorder=raw["envelope"]["smooth_polyorder"],
        output_dir=raw["output"]["dir"],
    )
