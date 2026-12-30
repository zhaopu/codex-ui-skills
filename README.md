# Codex UI Skills

两项可搭配使用的 Codex 技能，覆盖网页设计、交互动效和页面验收。

| 技能 | 适合的任务 |
| --- | --- |
| [ui-design](skills/ui-design/SKILL.md) | 设计或改进官网、业务后台和移动页面，安排布局、配色、排版与组件状态，检查实际页面 |
| [ui-motion](skills/ui-motion/SKILL.md) | 实现布局过渡、拖拽排序、数字滚动、按钮反馈、液态玻璃、文字入场和缓动曲线 |

做交互页面时，`ui-design` 先确定页面结构和控件状态，再由 `ui-motion` 处理状态变化。只调整动效时可以单独使用 `ui-motion`。安装技能不会自动给前端项目安装依赖。

## 安装到个人技能目录

下载或克隆仓库，在仓库根目录运行以下命令。适用于 macOS 和 Linux。两个目录需要放在同一层，已存在的同名技能会跳过。

```sh
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
for name in ui-design ui-motion; do
  if [ -e "$dest/$name" ] || [ -L "$dest/$name" ]; then
    printf '已存在，跳过 %s\n' "$name"
  else
    cp -R "skills/$name" "$dest/"
  fi
done
```

在 Codex 新会话中可以直接描述需求，也可以用 `$ui-design` 或 `$ui-motion` 指定技能。

## 使用示例

- 用 `$ui-design` 做客户列表页。桌面端右侧展开跟进记录，手机端返回列表时保留筛选和滚动位置。
- 用 `$ui-motion` 优化侧栏收起时的布局过渡，保持文字清晰，并支持减少动态效果。

## 离线设计资料

`ui-design` 附带中文和英文检索。安装后可用 Python 3 查询，无需额外安装第三方包。

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/ui-design/scripts/lookup.py" product "客户管理" -n 1
```

[设计资料来源与许可](skills/ui-design/references/sources.md) · [动效工具选型与接入说明](skills/ui-motion/SKILL.md)
