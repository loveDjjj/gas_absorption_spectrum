from gas_spectrum.config import load_config
from gas_spectrum.hapi_client import prepare_hitran_table
from gas_spectrum.io import save_outputs
from gas_spectrum.peaks import build_smoothed_envelope, detect_filtered_peaks
from gas_spectrum.plotting import plot_spectrum
from gas_spectrum.spectrum import calculate_spectrum


def main() -> None:
    """运行完整的气体吸收谱计算流程。"""

    config = load_config("config.yaml")

    prepare_hitran_table(config)
    spectrum = calculate_spectrum(config)
    peaks = detect_filtered_peaks(spectrum, config)
    envelope = build_smoothed_envelope(spectrum, peaks, config)

    save_outputs(spectrum, peaks, envelope, config)
    plot_spectrum(spectrum, peaks, envelope, config)

    print("Done.")
    print(f"Output directory: {config.output_dir}")
    print(f"Peak threshold: {config.peak_height_threshold:.2f}")
    print(f"Minimum peak spacing: {config.min_peak_spacing_um:.2f} um")
    print(f"Peak count: {len(peaks['absorption_norm'])}")


if __name__ == "__main__":
    main()
