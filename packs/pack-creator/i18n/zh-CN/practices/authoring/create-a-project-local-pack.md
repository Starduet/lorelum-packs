# 创建项目局部 Pack

## 具体指导

**决策：** 使用 `lore init` 初始化局部层，并将权威源文件放在 `.lorelum/packs/<pack-name>/`
下，绝不把派生的索引或缓存状态提交进仓库。在工作树中保存规范源文件，能让分支、worktree 和日常代码评审直接管理 Pack，无需全局 Store 安装或清理生成产物。

- **创建项目层与 Pack 根目录：** 在局部层开始生效的目录下运行一次 `lore init`（缺失时创建
  `.lorelum/config.yaml`，不覆盖已有文件），再在 `.lorelum/packs/<pack-name>/` 下建立 `pack.yaml`
  与带必需 frontmatter 的英文规范 `practices/` 文件。不要求仓库使用 Git。
- **保持配置极简且仓库无缓存：** 省略配置字段以沿用默认继承；仅当该目录必须排除用户 Store 时设置
  `base: none`。切勿在 `.lorelum/`
  下创建或提交索引、向量、模型或 Backend 文件——Lorelum 将派生查询状态保存在用户缓存中并可从源重建。
- **无需模型即可本地验证：** 运行 `lore format .lorelum/packs/<pack-name>` 与
  `lore validate .lorelum/packs/<pack-name>`，在目标目录检查 `lore context status`，并通过
  `--mode keyword` 查询与 `lore get <practice-id>`
  确认可见。可复制的起始目录与命令见[项目局部 Pack 指南](resource:references/project-local-packs.md)。

## 例外与边界

**边界：** `lore init` 只创建
`.lorelum/config.yaml`，不生成 Pack 骨架也不配置向量模型。排查其他目录时可用
`--project-root`，日常工作仍应在所编辑目录中执行。本条只负责创建单个局部 Pack 根目录，父子层叠加优先级与 Registry 发布属于独立决定。当 Pack 通过校验、目标目录可发现它且
`.lorelum/` 下仅有规范源文件与配置时，即可停止。
