# 第一阶段：建立统一评估与四组基线对比

负责人：查博翰

开发分支：`feature/evaluation`；目标分支：`main`

GitHub Assignee：待提供本人 GitHub 用户名并确认仓库权限后绑定，目前由本任务正文记录负责人。

## 开发任务

- 实现 `Evaluator.evaluate(...)` 和评估入口，读取相同 test 清单比较 identity/resnet/ecc_identity/resnet_ecc。
- 按公共规范计算 MAE/RMSE/SSIM、landmark TRE(px)、覆盖率、失败率和耗时；缺真值填 null。
- 指标使用共同有效区域，计时包含 GPU 同步、预热和重复；失败样本单独报告并保留明细。
- 输出逐样本 CSV、汇总 JSON、实际配置、版本和清单摘要；提供对比表生成命令。

## 交付与验收

- 恒等图像 MAE/RMSE=0、SSIM≈1；已知 landmark 平移误差可手算核对。
- 空有效区/无真值/失败方法不会产生误导性的 0 分或静默丢弃。
- 四组方法读取相同 split；未实现的方法明确标记 not_run，不虚构结果。
- 给出小样本端到端 smoke 示例及中文报告模板。

## 共同约束

- 先阅读 `docs/接口与数据规范.md`、`configs/default.json`、`common/contracts.py` 和 `CONTRIBUTING.md`。
- 提供相关测试/检查命令与真实结果，不提交数据、模型权重或本地绝对路径。
- 跨模块接口变更在 PR 说明影响并邀请相关负责人审阅。
- 通过 PR 合并到 main，关联本 Issue；至少一位其他成员审阅且公共接口检查通过。
- 第一阶段尚未指定日历截止日期；实现、联调、验收进度在本 Issue 更新。
