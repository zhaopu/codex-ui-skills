# 玻璃、标题和背景

<a id="glass"></a>
## Liquid Glass React · 局部折射

[仓库、参数与浏览器支持](https://github.com/rdev/liquid-glass-react) · [npm 发布包](https://registry.npmjs.org/liquid-glass-react/1.1.1)

先确认要的是半透明磨砂还是边缘折射。磨砂用半透明底色、细边框和 `backdrop-filter: blur(...)` 即可。需要看到背景经过透镜边缘弯折时，再评估 `import LiquidGlass from 'liquid-glass-react'`。

- 以所选发布包的依赖要求为准。例如 npm 的 `liquid-glass-react@1.1.1` 要求 React 和 React DOM 均为 19 或更高。不要仅凭仓库主分支判断兼容性。
- React 18 等不兼容环境先做好磨砂底层。仍需折射时，可参考[官方滤镜实现](https://github.com/rdev/liquid-glass-react/blob/master/src/index.tsx)，在独立装饰层用 `backdrop-filter` 模糊背景，再用带 `feDisplacementMap` 的 SVG 滤镜让边缘像素偏移。浏览器能识别语法不代表能渲染折射，需在目标浏览器查看实际效果。
- 先放在有真实背景细节的小范围浮层。用 `displacementScale` 调边缘弯折，`blurAmount` 调模糊，`elasticity` 调跟手程度。背景参与折射，前景保留清晰的文字与原生可操作控件。检查点击、焦点边框和滚动时的可读性。
- 官方注明 Safari 和 Firefox 可能看不到位移折射。提供有足够对比度的半透明底色或实色底，即使无模糊也能读清。减少动态效果时停用指针跟随。若用户明确要求折射，交付时区分实际验证的折射和磨砂降级。

<a id="text"></a>
## React Bits · 逐字入场与慢速背景

[仓库](https://github.com/DavidHDev/react-bits) · [组件目录](https://reactbits.dev/llms.txt) · [许可](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md)

React Bits 允许在网站和应用中使用，附加条款限制组件本身的转售、再许可和再分发，包括打包和移植形式。按项目选择 TypeScript 或 JavaScript、普通 CSS 或 Tailwind CSS，只取命中的组件。先检查该组件的依赖和样式，简单入场可复用现有动效能力。

| 效果 | 实现与检查 |
| --- | --- |
| [SplitText](https://www.reactbits.dev/text-animations/split-text) | 标题逐字用 `splitType="chars"`，`delay` 按毫秒计。控制整句出现的总时长，长句改按词、行或短语。保留完整标题语义，读屏只读一次。检查中文标点、组合字符、字体加载和窄屏换行 |
| [Aurora](https://www.reactbits.dev/backgrounds/aurora) | 调低 `speed`，把装饰层放在正文后面，设置 `pointer-events: none` 和 `aria-hidden="true"`。检查最亮一帧的文字对比度。WebGL 2 不可用、性能不足或用户开启减少动态效果时，显示静态渐变并停止绘制 |

标题和背景同时出现时，让标题先读得清。离屏或切换标签页时暂停持续绘制，卸载时清理帧回调、监听器和图形资源。浏览器脚本尚未运行时，标题仍应可见。
