from hapi import db_begin, fetch

from gas_spectrum.config import SpectrumConfig


def prepare_hitran_table(config: SpectrumConfig) -> None:
    """初始化 HAPI 数据库目录，并获取指定分子在目标波数范围内的谱线数据。"""

    db_begin(config.db_dir)

    fetch(
        config.table_name,
        config.molecule_id,
        config.isotopologue_id,
        config.omega_min,
        config.omega_max,
    )
