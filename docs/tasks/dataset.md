# 第一阶段：建立数据清单、加载器与无泄漏划分

负责人：张诚

开发分支：`feature/dataset`；目标分支：`main`

GitHub Assignee：待提供本人 GitHub 用户名并确认仓库权限后绑定，目前由本任务正文记录负责人。

## 开发任务

- 实现 `DatasetReader.load(manifest_path, split, config)`，按 JSONL 规范读取 PNG 并转 float32 [0,1]。
- 提供 manifest 生成与校验：字段、唯一 ID、路径边界、图像尺寸、矩阵、landmarks、mask。
- 按 wafer_id 固定 seed 划分 train/val/test，保存划分及清单摘要；合成母样本派生数据不得跨集合。
- 与 geometry 对接合成样本导出；提供 ResNet 需要的配对输入加载适配。

## 交付与验收

- 重复 ID、越界路径、缺图、错误尺寸/矩阵能给出清晰错误。
- 三个 split 的 wafer_id 无交集，同 seed 可复现。
- 小型 fixture 完成生成→保存→加载，像素、矩阵方向和 mask 无变化。

## 共同约束

- 先阅读 `docs/接口与数据规范.md`、`configs/default.json`、`common/contracts.py` 和 `CONTRIBUTING.md`。
- 提供相关测试/检查命令与真实结果，不提交数据、模型权重或本地绝对路径。
- 跨模块接口变更在 PR 说明影响并邀请相关负责人审阅。
- 通过 PR 合并到 main，关联本 Issue；至少一位其他成员审阅且公共接口检查通过。
- 第一阶段尚未指定日历截止日期；实现、联调、验收进度在本 Issue 更新。
