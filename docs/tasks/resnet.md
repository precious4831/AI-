# 第一阶段：实现 ResNet 仿射初值估计基线

负责人：张晨杰

开发分支：`feature/resnet`；目标分支：`main`

GitHub Assignee：待提供本人 GitHub 用户名并确认仓库权限后绑定，目前由本任务正文记录负责人。

## 开发任务

- 实现 `InitialEstimator.predict(sample, config)` 及训练/验证入口，输入通道 `[reference,moving]`。
- 使用 resnet18、2 通道输入、6 参数 normalized forward 仿射输出；以 identity 初始化输出层。
- 明确像素/归一化矩阵转换和采样时取逆，训练损失写入方法说明；仅用 train/val 训练选参。
- 保存 best checkpoint、完整配置、seed、Git SHA、环境版本与训练日志。

## 交付与验收

- 恒等变换和平移样例的输出方向、shape、单位检查通过。
- 小样本可完成训练/验证/保存/加载，加载前后推理一致；报告真实损失，不预设准确率。
- predict 返回公共 RegistrationResult，失败不产生 NaN/奇异矩阵伪成功。

## 共同约束

- 先阅读 `docs/接口与数据规范.md`、`configs/default.json`、`common/contracts.py` 和 `CONTRIBUTING.md`。
- 提供相关测试/检查命令与真实结果，不提交数据、模型权重或本地绝对路径。
- 跨模块接口变更在 PR 说明影响并邀请相关负责人审阅。
- 通过 PR 合并到 main，关联本 Issue；至少一位其他成员审阅且公共接口检查通过。
- 第一阶段尚未指定日历截止日期；实现、联调、验收进度在本 Issue 更新。
