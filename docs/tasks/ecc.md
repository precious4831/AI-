# 第一阶段：实现 ECC 精配准及失败回退

负责人：李哲熹

开发分支：`feature/ecc`；目标分支：`main`

GitHub Assignee：待提供本人 GitHub 用户名并确认仓库权限后绑定，目前由本任务正文记录负责人。

## 开发任务

- 实现 `Refiner.refine(sample, initial, config)`，支持 identity 初值与 ResNet 初值。
- 内部适配 OpenCV reference→moving warp，公共输入/输出始终 moving→reference。
- 接入公共迭代次数、epsilon、Gaussian 滤波参数；记录 ECC 系数和耗时。
- 捕获不收敛、低纹理、奇异初值等失败，回退初值并保留 failed 状态与错误信息。

## 交付与验收

- 单位、已知平移/小角旋转验证矩阵方向，至少检查一个不对称图案。
- 常量图像/无重叠失败不会中断整批，也不会被算作成功。
- 提供 ECC-only 和 ResNet+ECC 统一调用样例及中文说明。

## 共同约束

- 先阅读 `docs/接口与数据规范.md`、`configs/default.json`、`common/contracts.py` 和 `CONTRIBUTING.md`。
- 提供相关测试/检查命令与真实结果，不提交数据、模型权重或本地绝对路径。
- 跨模块接口变更在 PR 说明影响并邀请相关负责人审阅。
- 通过 PR 合并到 main，关联本 Issue；至少一位其他成员审阅且公共接口检查通过。
- 第一阶段尚未指定日历截止日期；实现、联调、验收进度在本 Issue 更新。
