# 布局、排序与缓动

<a id="motion"></a>
## Motion · 面板和相邻元素

[仓库](https://github.com/motiondivision/motion) · [布局动画](https://motion.dev/docs/react-layout-animations) · [减少动态效果](https://motion.dev/docs/react-accessibility)

React 项目使用 `motion` 包的 `motion/react` 入口。已有 `framer-motion` 时先核对现有接口，避免为同一种效果再引一套。Vue 可评估 `motion-v`，原生 JavaScript 可用 `motion`。

1. 用状态切换真实布局，例如侧栏宽度或网格列宽。给改变尺寸的面板和受影响的相邻容器加 `layout`。只需要移动的标题或图标用 `layout="position"`。各自独立渲染、需要同步测量时再包 `LayoutGroup`。
2. 从低回弹开始，例如 `transition={{ layout: { type: "spring", stiffness: 380, damping: 36 } }}`。避免同时给同一宽度加 CSS 过渡。若长文在缩放中变形，固定内层排版或只平移内容。
3. 在适用的局部范围用 `<MotionConfig reducedMotion="user">`。这会处理 Motion 的变换和布局动画。其他 CSS、画布和自动播放仍需分别处理。连续展开、收起时检查焦点和内容位置。

<a id="sort"></a>
## dnd kit · 可取消的排序

[仓库](https://github.com/clauderic/dnd-kit) · [接口对照](https://dndkit.com/react/guides/migration/) · [排序状态](https://dndkit.com/react/guides/sortable-state-management/)

先看项目已有导入，整条交互使用同一套接口。下表适用于 React 单列表。

| 已有依赖 | 拖动时 | 放下时 |
| --- | --- | --- |
| `@dnd-kit/react` | `DragDropProvider` 配合从 `@dnd-kit/react/sortable` 导入的 `useSortable({ id, index })`，默认支持预先让位 | 跳过 `event.canceled`，用 `@dnd-kit/helpers` 的 `move(items, event)` 得到新顺序。手动计算时检查可排序来源的 `initialIndex` 与 `index` |
| `@dnd-kit/core` 和 `@dnd-kit/sortable` | `DndContext` 包含 `SortableContext`，让 `items` 与界面顺序一致。按 `useSortable({ id })` 返回的样式移动 | 确认有落点、前后位置有效且不同，再用 `arrayMove`。取消时还原 |

- `@dnd-kit/react/sortable` 是导入路径。用业务记录的稳定 ID 作拖拽标识和 React key，数组下标只表示位置。默认预排序时，来源与目标 ID 相同也可能已移位。
- 排序库控制外层位移，按压、阴影等装饰放内层，避免 Motion 再次移动外层。触摸手势限制在手柄，保留列表滚动。为手柄提供名称、键盘操作及可见焦点，必要时提供上移和下移按钮。
- 区分拖动预览和最终提交。跨列实时改动时记住起始顺序，取消时恢复。已有持久化逻辑只在有效放下后提交一次，失败时还原并提示。验证取消、拖回原处以及保存后的显示顺序。

<a id="easing"></a>
## Bézier Easing · 统一变化节奏

[仓库与用法](https://github.com/gre/bezier-easing)

只改 CSS 时间曲线可从 `cubic-bezier(0.22, 1, 0.36, 1)` 开始。Motion 的定时过渡可直接用 `ease: [0.22, 1, 0.36, 1]`。两个控制点的横坐标都在 0 到 1 之间，纵坐标超出时可能越过终值。弹簧用阻尼和刚度调节。

需要在 Canvas 或 JavaScript 中按时间采样时，可用 `import BezierEasing from 'bezier-easing'`。循环外构造 `const ease = BezierEasing(0.22, 1, 0.36, 1)`。将已过时间除以总时长，把结果限制到 0 到 1，再求 `ease(t)`。零时长直接到终点。中断时从当前值继续，结束或卸载时取消帧回调。
