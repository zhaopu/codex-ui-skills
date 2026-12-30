# 数字、按钮与进度反馈

<a id="numbers"></a>
## NumberFlow · 逐位滚动

[仓库](https://github.com/barvian/number-flow) · [React 用法](https://number-flow.barvian.me/) · [Vue 用法](https://number-flow.barvian.me/vue)

React 用 `import NumberFlow from '@number-flow/react'`（[发布包的依赖要求](https://registry.npmjs.org/@number-flow%2Freact/0.6.2)），Vue 用 `@number-flow/vue`。沿用业务数据的单位、精度、币种与地区。先确认接口返回的是比例还是百分数。

| 数据含义 | React 写法 | 预期显示 |
| --- | --- | --- |
| 比例，0 到 1 | `<NumberFlow value={ratio} format={{ style: 'percent' }} />` | 0.72 显示为 72% |
| 已是百分数，0 到 100，固定后缀 | `<NumberFlow value={percent} suffix="%" />` | 72 显示为 72% |

若要求百分号完全固定，给单位单独留一列，省去 `style: 'percent'` 和 `suffix`。下面的写法适用于已确认在 0 到 1 之间、按整数显示的上传进度。传完前最多显示 99%。如果接口已经给出百分数，直接使用该值。

```tsx
import NumberFlow from '@number-flow/react'

function UploadPercent({ ratio }: { ratio: number }) {
  const percent = ratio === 1 ? 100 : Math.min(99, Math.round(ratio * 100))
  return (
    <span style={{
      display: 'inline-grid', gridTemplateColumns: '3ch auto',
      alignItems: 'baseline', fontVariantNumeric: 'tabular-nums'
    }}>
      <span style={{ textAlign: 'right' }}><NumberFlow value={percent} /></span>
      <span>%</span>
    </span>
  )
}
```

始终传数字，保持组件的 key 稳定。根据字体和最长结果调整预留宽度。检查跨位数、下降和连续更新。保留 `respectMotionPreference` 默认行为，需要静态显示时用 `animated={false}`。读屏只提供完整结果，避免逐帧播报。

<a id="controls"></a>
## Animate UI · 开关、按压与复制

[仓库](https://github.com/imskyleen/animate-ui) · [依赖与入口](https://animate-ui.com/docs/react) · [许可](https://github.com/imskyleen/animate-ui/blob/main/LICENSE.md)

Animate UI 允许在应用和网站中使用，附加条款限制原样组件的单独或打包转售与再分发。使用 `@animate-ui/react` 前核对 React、Motion 和目标组件的依赖。项目已有本地组件时，优先保留它的属性、样式和交互语义。

| 场景 | 实现要点 |
| --- | --- |
| [开关](https://animate-ui.com/docs/primitives/radix-ui/switch) | 沿用项目已有的 Radix UI、Base UI 或 React Aria。Radix 入口为 `@animate-ui/react/primitives/radix-ui`。用 `Switch.Root` 管状态，`Switch.Thumb` 做回弹。保留标签、空格键和禁用状态 |
| [按钮](https://animate-ui.com/docs/primitives/animate-ui/button) | `@animate-ui/react/primitives/buttons/button` 提供按压反馈。用真实请求控制等待、成功和失败。等待时防重复提交，失败时可重试。固定图标占位并居中，文字变化时避免按钮宽度跳动 |
| [复制](https://animate-ui.com/docs/primitives/animate-ui/copy-button) | 有合适依赖时可从 `@animate-ui/react/primitives/buttons/copy` 取 `CopyButton`、`CopyButtonIcon`。只需复制提示时，已有按钮加 `navigator.clipboard.writeText` 即可。等待实际写入成功再显示对勾，权限被拒或接口不可用时给可选中的文本 |

保留可读的按钮名称。异步处理中可用 `aria-busy`，结果用简短状态文字说明。定时器只控制提示何时消失，连续点击时清理上一次计时。

<a id="progress"></a>
## Magic UI · 任务进度和阅读进度

[公开仓库](https://github.com/magicuidesign/magicui) · [许可](https://github.com/magicuidesign/magicui/blob/main/LICENSE.md)

从公开组件页手动引入或按现有 shadcn 配置添加单个组件。检查样式、别名和新增依赖，避免覆盖本地组件。默认使用免费组件，Pro 内容单独核对授权。

- **任务进度**可用 [AnimatedCircularProgressBar](https://magicui.design/docs/components/animated-circular-progress-bar)。按实值传入 `value`、`min`、`max` 和两种圆环颜色。先确认上限大于下限，超出范围的显示值限制到边界。组件内置百分数，搭配 NumberFlow 时替换原数字，圆环和文字共用同一进度及舍入规则。
- **阅读进度**可用 [ScrollProgress](https://magicui.design/docs/components/scroll-progress)。确认实际滚动发生在页面还是内层容器，内容不足一屏时隐藏无意义的进度条。
- **没有确定进度**时显示等待状态。避免生成虚假的百分比。原生 `<progress>` 或带名称的 `role="progressbar"` 可提供读屏语义，后者按真实范围设置上下限和当前值，无法确定时省略当前值。
