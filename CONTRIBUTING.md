# 中文协作流程

`main` 是稳定主分支。初始化基线完成后，各成员只在本人开发分支工作，通过 PR 合入 main；不得强推、改写共享历史或直接向 main 提交日常开发代码。

```bash
git clone https://github.com/precious4831/AI-.git
cd AI-
git switch feature/geometry  # 换成自己的分支
git fetch origin
git merge origin/main
# 实现本模块，运行相关测试
git add <本次修改的文件>
git commit -m "实现：说明本次修改"
git push -u origin feature/geometry
```

在 GitHub 创建目标为 main 的 PR，正文使用中文并关联任务 `Closes #任务号`。说明解决的问题、接口变化、测试命令和真实结果、配置/数据变动及限制。至少由一位其他成员审阅并通过公共接口检查后合并；发现失败检查应先修复。分支保护是否已实际启用，以仓库 Settings 的远程状态为准，不能用本文件代替保护规则。

负责人名录见 `docs/团队分工.md`。Git 分支本身没有“负责人”字段；此处负责人是项目分工。六人的 GitHub 用户名尚未提供，Issues 暂以正文写明负责人；确认用户名并具备协作者权限后再绑定 Assignee/CODEOWNERS，不猜测账号、不自动邀请陌生用户。

公共接口、坐标系、数据格式和默认参数分别以 `common/contracts.py`、`docs/接口与数据规范.md`、`configs/default.json` 为准。跨模块变更先在 Issue/PR 中写清迁移方案并邀请受影响模块负责人审阅。

本地快速检查：`python -m unittest discover -s tests -v`（需要 numpy）。完整环境使用 Python 3.11：`python -m venv .venv`、激活后 `python -m pip install -r requirements.txt`。本仓库当前是开发骨架，尚无可运行的端到端训练程序。

不提交原始大数据、训练权重、账号密钥或个人本机路径。不覆盖他人的现有代码；冲突应保留历史、理解差异后正常合并。mechanics 的技术方案、负责人和额外依赖暂定，须单独讨论后通过 PR 启用。
