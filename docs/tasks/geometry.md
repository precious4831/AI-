# 第一阶段：实现几何模型与可复现仿射样本生成

负责人：黄坤元

开发分支：`feature/geometry`；目标分支：`main`

GitHub Assignee：待提供本人 GitHub 用户名并确认仓库权限后绑定，目前由本任务正文记录负责人。

## 开发任务

- 实现 `GeometryGenerator.generate(seed, config)`，构造合成晶圆图像/标记点及 reference/moving 图像对。
- 根据公共参数生成旋转、平移、缩放、x-shear，输出完整 moving→reference 标签和 landmarks。
- 明确合成图像的生成方向、变换顺序、中心点、边界处理；提供小样本命令和可视化示例。

## 交付与验收

- 单位变换、已知平移、中心旋转三类检查通过，landmarks 与标签一致。
- 同 seed/config 重复生成结果一致；不改调用方全局随机状态。
- 交付代码、中文说明、至少一个可运行小样例和验证结果。

## 共同约束

- 先阅读 `docs/接口与数据规范.md`、`configs/default.json`、`common/contracts.py` 和 `CONTRIBUTING.md`。
- 提供相关测试/检查命令与真实结果，不提交数据、模型权重或本地绝对路径。
- 跨模块接口变更在 PR 说明影响并邀请相关负责人审阅。
- 通过 PR 合并到 main，关联本 Issue；至少一位其他成员审阅且公共接口检查通过。
- 第一阶段尚未指定日历截止日期；实现、联调、验收进度在本 Issue 更新。
