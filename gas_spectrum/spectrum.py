import numpy as np
from hapi import absorptionCoefficient_Voigt

from gas_spectrum.config import SpectrumConfig


def calculate_spectrum(config: SpectrumConfig) -> dict[str, np.ndarray]:
    """计算 Voigt 吸收谱，并返回按波长升序排列的归一化结果。"""

    nu, coef = absorptionCoefficient_Voigt(
        SourceTables=config.table_name,
        OmegaRange=[config.omega_min, config.omega_max],
        OmegaStep=config.omega_step,
        HITRAN_units=False,
        Environment={
            "T": config.temperature,
            "p": config.pressure,
        },
    )

    wavenumber = np.asarray(nu, dtype=float)
    coefficient = np.asarray(coef, dtype=float)

    # 将吸收系数归一化到 0-1，方便不同参数下比较峰值和包络。
    absorption_norm = coefficient / np.max(coefficient)

    # HAPI 返回的是波数 cm-1；这里转换为波长 um：lambda = 10000 / nu。
    wavelength = 1e4 / wavenumber
    sort_idx = np.argsort(wavelength)

    return {
        "wavenumber": wavenumber[sort_idx],
        "wavelength": wavelength[sort_idx],
        "absorption_norm": absorption_norm[sort_idx],
    }
