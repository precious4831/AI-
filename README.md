# AI-

## 项目说明

本项目以晶圆图像的二维配准与校正为第一阶段协作基线，预留后续晶圆翘曲力学仿真。流程为：**几何合成 → 数据集 → ResNet 初值 → ECC 精配准 → 图像校正 → 评估**。

当前完成项目骨架、公共接口和分工，不代表六个算法模块已经实现。所有现有内容及初始 Git 历史保留。

## 团队与开发分支

| 模块 | 分支 | 负责人 |
| --- | --- | --- |
| 几何建模 | `feature/geometry` | 黄坤元 |
| 数据集 | `feature/dataset` | 张诚 |
| ResNet | `feature/resnet` | 张晨杰 |
| ECC | `feature/ecc` | 李哲熹 |
| 图像校正 | `feature/correction` | 张师搏 |
| 评估 | `feature/evaluation` | 查博翰 |
| 后续力学仿真 | `feature/mechanics` | 暂定，技术方案暂定 |

负责人是项目分工；GitHub 用户名尚未确认，因此暂不设置个人 Assignee 或 CODEOWNERS。[第一阶段任务说明](docs/tasks/)记录六人的交付物和验收标准；远程 Issues 作为后续进度入口。

## 目录结构

```text
common/         公共数据结构、协议、坐标转换
configs/        统一默认实验参数
geometry/       几何建模与合成数据
dataset/        数据集与清单
resnet/         仿射初值估计
ecc/            ECC 精配准
correction/     校正与有效区域
evaluation/     指标与基线对比
mechanics/      后续晶圆翘曲仿真预留
docs/           接口、数据规范与任务说明
tests/          公共契约回归检查
.github/        PR、Issue 模板和接口检查工作流
```

## 环境与快速检查

建议 Python 3.11，依赖见 [requirements.txt](requirements.txt)。CUDA 版 PyTorch 需按官方安装方式选择匹配版本；默认配置 `device=auto`，代码由负责人实现时明确设备选择与回退行为。

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 使用 .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

原始数据置于 `data/`、权重置于 `checkpoints/`、实验输出置于 `outputs/`，三者不入 Git。当前没有可运行的端到端训练入口，各模块实现后补充用法。

## 统一约定

- 统一配置：[configs/default.json](configs/default.json)。合成基线使用 512×512、seed=42、按 wafer_id 划分 70%/15%/15%；这些是起步默认值，实际物理参数待确认。
- 坐标：点 `(x,y)`，数组 `[y,x]`，左上像素中心 `(0,0)`，x 向右、y 向下。
- 公共矩阵：3×3、moving→reference；采样时取逆，ECC 原始矩阵必须通过适配层转换。
- 数据：灰度 PNG + UTF-8 JSONL，加载为 float32 [0,1]；无标定时 `pixel_size_mm=null`。
- 规范与评估细则：[接口与数据规范](docs/接口与数据规范.md)；代码接口：[common/contracts.py](common/contracts.py)。

## 协作与 main 稳定性

`main` 是稳定主分支。日常开发在上述 feature 分支，通过 PR 合入 main；至少一位其他成员审阅，公共接口检查通过后合并。禁止强推和覆盖已有代码。完整流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。远程分支保护是否启用以 GitHub Settings 的实际状态为准。

mechanics 当前禁用，只保留目录、分支和扩展说明，后续通过独立 Issue/PR 确认负责人和技术路线。
