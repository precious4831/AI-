# 第一阶段：实现图像校正、采样约定与有效区域

负责人：张师搏

开发分支：`feature/correction`；目标分支：`main`

GitHub Assignee：待提供本人 GitHub 用户名并确认仓库权限后绑定，目前由本任务正文记录负责人。

## 开发任务

- 实现 `Corrector.warp(sample, result, config)`，以参考帧尺寸输出校正图像和 bool 有效 mask。
- 统一 forward 仿射在 OpenCV/PyTorch 中的采样适配、bilinear、零填充和 align_corners=True。
- mask 最近邻采样，剔除越界及插值支持域无效像素；保留数据提供的有效区域。
- 提供 reference/moving/corrected/差分/有效区域可视化，输出到 outputs 而非 Git。

## 交付与验收

- 恒等变换图像不变、已知平移后 landmarks 对齐。
- 显式检查正向/逆向矩阵混用及图像边界；mask 正确排除填充。
- 输出 shape、dtype、值域符合契约，不修改输入；支持 failed 初值回退结果并保留状态。

## 共同约束

- 先阅读 `docs/接口与数据规范.md`、`configs/default.json`、`common/contracts.py` 和 `CONTRIBUTING.md`。
- 提供相关测试/检查命令与真实结果，不提交数据、模型权重或本地绝对路径。
- 跨模块接口变更在 PR 说明影响并邀请相关负责人审阅。
- 通过 PR 合并到 main，关联本 Issue；至少一位其他成员审阅且公共接口检查通过。
- 第一阶段尚未指定日历截止日期；实现、联调、验收进度在本 Issue 更新。
