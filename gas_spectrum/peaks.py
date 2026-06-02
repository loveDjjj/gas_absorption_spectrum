import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.signal import find_peaks, savgol_filter

from gas_spectrum.config import SpectrumConfig


def filter_peaks_by_spacing(
    peak_wavelength: np.ndarray,
    peak_wavenumber: np.ndarray,
    peak_values: np.ndarray,
    min_spacing_um: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """按峰值强度优先筛选峰，避免相邻峰过密。

    逻辑是先保留强峰，再剔除距离已保留峰过近的弱峰，最后按波长排序输出。
    """

    if len(peak_wavelength) == 0:
        return peak_wavelength, peak_wavenumber, peak_values

    ranked_idx = np.argsort(peak_values)[::-1]
    kept_idx: list[int] = []

    for idx in ranked_idx:
        far_enough = all(
            abs(peak_wavelength[idx] - peak_wavelength[kept]) > min_spacing_um
            for kept in kept_idx
        )
        if far_enough:
            kept_idx.append(int(idx))

    kept_idx_array = np.array(sorted(kept_idx, key=lambda i: peak_wavelength[i]), dtype=int)

    return (
        peak_wavelength[kept_idx_array],
        peak_wavenumber[kept_idx_array],
        peak_values[kept_idx_array],
    )


def detect_filtered_peaks(
    spectrum: dict[str, np.ndarray],
    config: SpectrumConfig,
) -> dict[str, np.ndarray]:
    """检测归一化吸收谱中的峰值，并按最小波长间隔过滤。"""

    peak_indices, peak_properties = find_peaks(
        spectrum["absorption_norm"],
        height=config.peak_height_threshold,
    )

    peak_wavelength = spectrum["wavelength"][peak_indices]
    peak_wavenumber = spectrum["wavenumber"][peak_indices]
    peak_values = peak_properties["peak_heights"]

    peak_wavelength, peak_wavenumber, peak_values = filter_peaks_by_spacing(
        peak_wavelength,
        peak_wavenumber,
        peak_values,
        config.min_peak_spacing_um,
    )

    return {
        "wavelength": peak_wavelength,
        "wavenumber": peak_wavenumber,
        "absorption_norm": peak_values,
    }


def build_smoothed_envelope(
    spectrum: dict[str, np.ndarray],
    peaks: dict[str, np.ndarray],
    config: SpectrumConfig,
) -> np.ndarray:
    """根据峰值点构建平滑包络。

    先用 PCHIP 形状保持插值连接峰值，再用 Savitzky-Golay 滤波平滑。
    """

    wavelength = spectrum["wavelength"]
    peak_wavelength = peaks["wavelength"]
    peak_values = peaks["absorption_norm"]
    envelope = np.zeros_like(wavelength, dtype=float)

    if len(peak_wavelength) == 0:
        return envelope

    x_anchor = np.concatenate(([wavelength[0]], peak_wavelength, [wavelength[-1]]))
    y_anchor = np.concatenate(([0.0], peak_values, [0.0]))

    interpolator = PchipInterpolator(x_anchor, y_anchor, extrapolate=False)
    envelope = interpolator(wavelength)
    envelope = np.where(np.isnan(envelope), 0.0, envelope)
    envelope = np.clip(envelope, 0, None)

    if len(envelope) < 5:
        return envelope

    # Savitzky-Golay 窗口必须是奇数，且不能超过数据长度。
    smooth_window = config.envelope_smooth_window
    if smooth_window >= len(envelope):
        smooth_window = len(envelope) - 1 if len(envelope) % 2 == 0 else len(envelope)
    if smooth_window % 2 == 0:
        smooth_window -= 1
    if smooth_window < 5:
        return envelope

    smooth_polyorder = min(config.envelope_smooth_polyorder, smooth_window - 1)
    envelope = savgol_filter(envelope, smooth_window, smooth_polyorder)
    envelope = np.clip(envelope, 0, 1.0)
    envelope[0] = 0.0
    envelope[-1] = 0.0

    return envelope
