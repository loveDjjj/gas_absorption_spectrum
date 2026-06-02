# Gas Absorption Spectrum

基于 HITRAN HAPI 计算指定气体分子的 line-by-line 吸收谱，并提取峰值和平滑包络。

## 功能

- 从 HITRAN 下载或读取指定分子的谱线数据
- 计算 Voigt 吸收系数
- 将波数 `cm-1` 转换为波长 `um`
- 对吸收谱进行归一化
- 提取吸收峰，并按最小波长间距过滤
- 生成平滑峰值包络
- 输出 CSV 数据和 PNG 图像

## 项目结构

```text
.
├── config.yaml              # 运行参数配置
├── main.py                  # 主入口，串联完整流程
├── requirements.txt         # Python 依赖
├── gas_spectrum/
│   ├── config.py            # 读取 YAML 配置并计算派生参数
│   ├── hapi_client.py       # HAPI 数据库初始化和 HITRAN 数据获取
│   ├── spectrum.py          # 吸收谱计算、归一化和波长转换
│   ├── peaks.py             # 峰值检测、峰值过滤和包络构建
│   ├── io.py                # CSV 输出
│   └── plotting.py          # 图像绘制
├── outputs/                 # 运行输出，默认不提交到 Git
└── outputs_exmaple/         # 示例输出，可提交到 Git
```

## 安装依赖

当前项目使用 `conda` 环境 `myenv`：

```bash
conda run -n myenv python -c "import hapi, numpy, pandas, matplotlib, scipy, yaml"
```

如果需要重新安装依赖：

```bash
conda run -n myenv pip install -r requirements.txt
```

## 配置

编辑 `config.yaml`。常用参数包括：

| 参数 | 说明 |
| --- | --- |
| `hitran.table_name` | HAPI 表名，也会作为输出文件名前缀 |
| `hitran.molecule_id` | HITRAN 分子编号 |
| `range.wavelength_min_um` | 波长下限，单位 `um` |
| `range.wavelength_max_um` | 波长上限，单位 `um` |
| `range.omega_step` | 波数步长，单位 `cm-1` |
| `environment.temperature` | 温度，单位 `K` |
| `environment.pressure` | 压力，单位 `atm` |
| `peaks.height_threshold` | 归一化峰值阈值 |
| `peaks.min_spacing_um` | 峰值最小间距，单位 `um` |
| `envelope.smooth_window` | 包络平滑窗口 |
| `output.dir` | 输出目录 |

## 运行

```bash
conda run -n myenv python main.py
```

## 输出

默认输出到 `outputs/`：

- `CH2O_line_by_line_data.csv`：归一化 line-by-line 吸收谱
- `CH2O_line_by_line_peak_points.csv`：筛选后的峰值点
- `CH2O_envelope_data.csv`：平滑包络数据
- `CH2O_line_by_line_peaks_envelope.png`：吸收谱、峰值和包络图

## 示例图像

下面是 `outputs_exmaple/CH2O_line_by_line_peaks_envelope.png` 的示例输出：

![CH2O line-by-line absorption with peaks and envelope](outputs_exmaple/CH2O_line_by_line_peaks_envelope.png)

## 示例数据

### 峰值点数据

`outputs_exmaple/CH2O_line_by_line_peak_points.csv` 前几行：

| Peak_Wavelength_um | Peak_Wavenumber_cm-1 | Peak_Normalized_Absorption |
| --- | --- | --- |
| 3.193402005669353 | 3131.456666666667 | 0.010005122459355498 |
| 3.2341456788579586 | 3092.0066666666667 | 0.013737670586708243 |
| 3.2569824274941426 | 3070.326666666667 | 0.017617274597722898 |
| 3.293930603470046 | 3035.8866666666668 | 0.018517387250176487 |
| 3.314159081845368 | 3017.3566666666666 | 0.05042522397664574 |

### Line-by-line 吸收谱数据

`outputs_exmaple/CH2O_line_by_line_data.csv` 前几行：

| Wavelength_um | LineByLine_Normalized |
| --- | --- |
| 3.0000060000119997 | 1.0003475665207005e-06 |
| 3.0000150000750003 | 1.0607670450037833e-06 |
| 3.0000240001920013 | 1.1250921003591125e-06 |
| 3.0000330003630036 | 1.1934574275040398e-06 |
| 3.000042000588008 | 1.2660385734016773e-06 |

### 平滑包络数据

`outputs_exmaple/CH2O_envelope_data.csv` 前几行：

| Wavelength_um | Smoothed_Envelope_Normalized |
| --- | --- |
| 3.0000060000119997 | 0.0 |
| 3.0000150000750003 | 1.6919927883984993e-07 |
| 3.0000240001920013 | 3.384275716231755e-07 |
| 3.0000330003630036 | 5.07696442334249e-07 |
| 3.000042000588008 | 6.770058900040137e-07 |

## 注意事项

- YAML 中的波长单位是 `um`，HAPI 内部使用的波数单位是 `cm-1`。
- `omega_step` 越小，谱线越精细，但计算时间和 CSV 文件体积也会增加。
- 当前默认分子为 CH2O，HITRAN `molecule_id` 为 `20`。
