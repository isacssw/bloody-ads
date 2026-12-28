<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/brand/logo-light.svg">
    <img src="docs/brand/logo-light.svg" alt="Bloody Ads" width="440">
  </picture>
</p>

<h1 align="center">把你心里的广告，做出来。</h1>

<p align="center"><b>你的广告，就是代码。</b><br>每一处都读得懂，每次改动都看得见，同一支广告随时能再做一遍。</p>

<p align="center">
  <a href="#快速开始">快速开始</a> ·
  <a href="#看看这些广告学学怎么做">广告示例</a> ·
  <a href="#技术细节">技术细节</a> ·
  <a href="#局限">局限</a> ·
  <a href="LICENSE">MIT</a>
</p>

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh.md">简体中文</a>
</p>

你知道自己要的是哪个瞬间：那句话，那一下停顿，光落在产品上的样子。

**告诉你的 AI 就好，像跟人说话一样。** AI 本来就擅长写代码，所以 Bloody Ads 把广告变成代码：每个字、每个节拍、每帧画面、每个声音，AI 都能摆放、检查、修改。它做出一版，自己看一遍，把不对的地方改好；你接着提意见，直到它成为你想要的那支广告。

**为什么要用代码？** AI 生图工具给你的是一张成品图。你只想改一个小地方，它却要把像素重新猜一遍，连你本来满意的部分也可能跟着变。在这里，画面是由代码画出来的。AI 可以打开代码，弄清价格为什么放在那个位置，告诉你两个版本之间到底改了什么，也能把同一支广告原样再画一遍。换个价格只是一处小改动，没碰到的地方都会保持原样。

[![一支正在播放的台灯广告：晚上 11 点，一盏灯仍亮得像正午；随后，另一盏灯随着窗外的日落慢慢暗下来](docs/proof/sundown-loop.webp)](docs/proof/sundown-16x9.mp4)

<p align="center"><b><a href="docs/proof/sundown-16x9.mp4">观看完整广告（有声）</a></b> · 21 秒，全部由 Bloody Ads 制作</p>

**静态广告、动态广告，还有分场景、带声音的完整视频广告，都能做。** 画幅适配 Stories 和 Reels（`9:16`）、信息流（`4:5` 和 `1:1`）以及宽屏（`16:9`）。免费，开源。

## 你来说，它来做、来检查、来修改

<table>
<tr><th width="50%">你说的话</th><th width="50%">你得到的</th></tr>
<tr>
<td><b>先说你想表达什么</b><br><br><i>“我们卖杯子，第二只半价。别光用嘴说，要让人一眼看到。”</i><br><br>AI 想出创意：既然是半价，那就只露半只杯子。接着把它做出来：文案、价格、动效和声音。</td>
<td><img src="docs/proof/second_half-draft.jpg" alt="一张黄色的方形广告，文案是“第二只半价”。画面里有一只完整的杯子，第二只被画面边缘切掉了一半"></td>
</tr>
<tr>
<td><b>哪里别扭就说哪里</b><br><br><i>“方形那张，£32 压在杯子的影子里了，给它留点空间。”</i><br><br>它挪开价格，重新跑一遍检查，再拿给你看。上面是修改前，下面是修改后。</td>
<td><img src="docs/proof/second_half-note.jpg" alt="修改前后的局部对比：价格原本碰到了影子，后来与影子拉开了距离"></td>
</tr>
<tr>
<td><b>再要一个版本</b><br><br><i>“再来个夏季版。橙色的，卖 £28。”</i><br><br>还是那支广告，换上新颜色、新价格，每种画幅都有。一支广告定稿之后，这样的版本很容易自动批量制作。</td>
<td><img src="docs/proof/second_half-summer.jpg" alt="同一支广告的橙色版，价格是 £28 和 £14"></td>
</tr>
</table>

在你两次发话之间，AI 会反复走这三步：

1. **制作。** 写好广告，并按你需要的每种画幅画出来。
2. **检查。** 看画面，跑检查。App 的按钮会不会挡住文字？在手机上看得清吗？文字停留得够久吗？音量合适吗？
3. **改进。** 发现问题就改好，再拿给你看。还有哪里不对，你接着说。

检查能找出做坏了的地方。至于创意好不好，还是由你说了算。

<sub>店铺和对话是为这个页面虚构的。广告、那处修改和夏季版都是真的，可以[在这里打开看](ads/second_half)。</sub>

## 它擅长画什么，什么时候需要照片

**代码画得好的，Bloody Ads 都很拿手。** 清晰利落的文字、产品包装、对比图和优惠信息、各种画幅的社交广告，还有视频和动效。你定好的颜色和字体，改多少版都不会走样。

**想用 3D 也可以。** 装上一个可选组件，AI 就能搭出 3D 的产品、摄影棚或打好光的房间，让产品转起来、让镜头动起来，再配上你的文案。你自己的 3D 模型也能用，包括带动画的角色。见[加入 3D](#加入-3d)。

**真人出镜，就需要真实照片。** 手、脸和日常生活场景，用代码拼出来会很假，所以我们要求 AI 不要硬画。你带上一张真实照片，Bloody Ads 就围绕它来做广告：摆好图片，排好文字，加上动效，再检查成品。

手头没有照片？AI 可以帮你找一张允许使用的，或者想一个不用照片也成立的创意。

## 快速开始

你需要一台搭载 Apple 芯片（M1 或更新）的 Mac、约 1 GB 可用空间，以及 [Homebrew](https://brew.sh)，用来安装视频工具 `ffmpeg`。

### 交给 AI 来做

请使用能在你的 Mac 上读写文件、运行命令的 AI 应用，比如 Claude Code、Codex 或 Cursor。浏览器里的聊天窗口做不了这一步。把下面这段话粘贴给它，最后一行换成你自己的内容：

```text
从 https://github.com/isacssw/bloody-ads.git 获取 Bloody Ads 并完成安装。
阅读 AGENTS.md 和 skills/bloody-ads/SKILL.md，按里面说的方式工作。
然后给我做一支广告：[你卖什么、卖给谁、想让他们看到什么]
```

### 或者自己动手

在“终端”里运行：

```sh
brew install ffmpeg
git clone https://github.com/isacssw/bloody-ads.git && cd bloody-ads
./bloody-ads setup              # 下载 124 MB，存放在这个文件夹里
./bloody-ads render less_time   # 你的第一支成品广告，几秒钟就好
open out/less_time              # 三种画幅的图片和视频
```

安装加上这第一支广告，大约占用 450 MB：包括这个文件夹里的工具链，以及它在 `~/.cache/blood` 里的缓存。继续制作和检查更多广告，会增加到 1 GB 左右；广告改得越多，缓存也会越大。

然后在你的 AI 应用里打开这个文件夹，让它做一支你自己的广告。

## 用上你自己的数据

有些事只有你知道，AI 不知道：哪支广告卖得好，哪支没有水花，顾客来信时爱用什么词。把这些放进一个文件夹，AI 就能从这里出发，不用瞎猜。

在 `brands/` 里给你的品牌建一个文件夹，手头有什么就放什么。不用整理得很整齐，也不必样样齐全。比如一家虚构的杯子店，可以这样放：

```text
brands/corner_cups/
  past-ads.csv       投过哪些广告，每单成本（CPA）多少，广告回报（ROAS）如何
  winners/           效果最好的那些广告的图片
  brand-guide.pdf    你的颜色、字体，还有绝不会说的话
  hooks.md           效果好的开场白，以及想试试的新开场白
  customers.md       顾客的原话
```

然后告诉 AI 去哪里看：

```text
把 brands/corner_cups 里的内容都读一遍，告诉我效果最好的那些广告有什么共同点。
然后据此做一支新广告，检查一遍，再告诉我你用到了哪些资料。
```

**什么都不用对接。** 阅读和思考交给你的 AI：从你的文件夹里了解什么有效，从 [AGENTS.md](AGENTS.md) 和[广告制作指南](skills/bloody-ads/SKILL.md)里了解在这里该怎么工作。制作和检查交给 Bloody Ads。检查能告诉你广告没有做坏；至于卖不卖得动，要投出去才知道。

Bloody Ads 不会把你的文件发到任何地方，但你的 AI 应用会读取它们，所以请先去掉顾客姓名和其他私密信息。如果要把你的这份项目分享给别人，别带上这个文件夹。

结构统一的品牌包，以及可供参考的优秀广告合集，计划在 `v0.3` 推出；目前靠的就是一个普通文件夹和你的 AI。

## 看看这些广告，学学怎么做

下面的品牌、产品、价格和事故全是虚构的，只有帕斯卡的那句引文是真的。

| 广告 | 内容 | 查看 |
|---|---|---|
| [`night_train`](ads/night_train/ad.blood) | 卧铺列车的静态广告，四种画幅 | [总览图](docs/proof/night_train-contact.jpg) · [信息流效果](docs/proof/night_train-feed-ui.jpg) |
| [`second_half`](ads/second_half/ad.blood) | 7.5 秒的杯子广告：第二只半价 | [总览图](docs/proof/second_half-contact.jpg) · [逐帧条](docs/proof/second_half-9x16-strip.jpg) · [视频](docs/proof/second_half-9x16.mp4) |
| [`less_time`](ads/less_time/ad.blood) | 10.5 秒的纯文字动画，为一款写作工具而做 | [总览图](docs/proof/less_time-contact.jpg) · [逐帧条](docs/proof/less_time-9x16-strip.jpg) · [视频](docs/proof/less_time-9x16.mp4) |
| [`small_hours`](ads/small_hours/ad.blood) | 23 秒的部署工具发布短片，五个场景 | [分镜图](docs/proof/small_hours-16x9-story.jpg) · [16:9](docs/proof/small_hours-16x9.mp4) · [9:16](docs/proof/small_hours-9x16.mp4) |
| [`sundown`](ads/sundown/ad.blood) | 21 秒的台灯广告，四个场景 | [分镜图](docs/proof/sundown-9x16-story.jpg) · [16:9](docs/proof/sundown-16x9.mp4) · [9:16](docs/proof/sundown-9x16.mp4) |

![night_train，四种画幅](docs/proof/night_train-contact.jpg)
![small_hours，五个场景](docs/proof/small_hours-16x9-story.jpg)

## 技术细节

从这里开始就是技术内容了。AI 会替你读，你可以不看。

广告用 [Blood](https://github.com/anomalyco/blood) 编写，由 CPU 绘制；同一份源码，每次得到的字节都完全相同。没有模板，也没有编辑器。

```sh
./bloody-ads list
./bloody-ads contact night_train      # 所有画幅拼成一张图，存到 out/night_train/
./bloody-ads story small_hours        # 逐个场景查看一支短片
./bloody-ads render sundown           # 先检查，再输出 PNG 和 H.264 MP4；这支较长，要等几分钟
./bloody-ads init my_ad               # 新建空白静态广告，各个角色已就位
./bloody-ads init my_film --film      # 新建空白短片，共三个场景
```

`setup` 会把固定版本的 Blood 放进 `.toolchain/`。你自己安装的 Blood 既不会被使用，也不会被改动。

### 一支广告长什么样

一支广告就是一个函数：输入画布和秒数，输出一幅画面。短片则再加上一卷场景（reel）和一份配乐（score）。

```blood
let r = core.Reel.new()
r.cut("alarm", .Hook, core.beat(BPM, 6.0))
r.join("graph", .Body, core.beat(BPM, 8.0), .Zoom, 0.6)
r.join("call", .Cta, core.beat(BPM, 8.0), .Cover { x: -1.0, y: 0.0 }, 0.7)

fn score(_: Ad, _c: core.Controls, mut m: sound.Mix) {
    m.bed(groove.play(), 0.0, -4.0)
    m.hit(sound.impact(), r.at("graph") + 1.9, -6.0, 0.0)
    if m.file("voice") is .Some(v) { m.speak(v, 0.6, 0.0) }     // 人声响起时，音乐会让出来
}
```

- **文字**：可变字体，换行均匀，字号自动适配，并按笔画的实际边缘对齐；单词或字母可以逐个出现、消失、变色。
- **光与形**：路径、图表、渐变、柔和的光斑、颗粒、蒙版、带透视的倾斜。
- **短片**：十种场景转场、有景深层次的镜头、关键帧、动态模糊、跟随人声的字幕。
- **声音**：内置小型合成器，可生成背景音乐和音效；也能用你自己的音频文件；人声响起时自动压低音乐，母带响度为 -16 LUFS。没有配乐的广告会带一条静音音轨，免得播放器和平台因为缺少音轨而出问题。
- **可调项**：用 `--set headline="..."` 就能改文案、价格和颜色，无需编译；一组设置可以存成一个 take。

### 配上人声

这是可选功能，其他部分都不依赖它：`setup`、`test`、`render` 等命令从不需要 Python 或模型。

```sh
./bloody-ads voice --setup                       # 只需一次：把本地英文语音 Kokoro 装进 .toolchain/kokoro（占用 316 MB）
./bloody-ads voice my_film                       # 朗读 ads/my_film/voice.txt，一行就是一条字幕
./bloody-ads voice my_film --voice am_michael --speed 1.1 --scene graph
./bloody-ads voice my_film --wav recording.wav   # 用你自己的录音，任何语言都行
./bloody-ads voice my_film --with ./my-tts       # 或接入任意程序：<文本文件> <要写入的 wav> <声音> <语速>
```

它会在 `ads/my_film/assets/` 里写入 `voice.wav` 和 `voice.json`（每一行、每个词开口的时间）；如果放不进场景或整支短片，它会告诉你。短片只读取这两个文件，所以渲染和验证时不会重新生成语音。每一行只朗读一次，结果存在 `build/voice/`，直到文字、声音、语速或模型有变才会重做。`b.spoken("voice", 0.6)` 给出字幕，逐词点亮。

### 加入 3D

这也是可选功能，其他部分都不依赖它：`setup`、`test`、`check`、`render` 和 `verify` 没有它照样能用，带 3D 的广告也一样。

```sh
./bloody-ads setup --with-3d           # 只需一次：安装无界面版 Blender，名为 Baku（下载 203 MB，占用 810 MB）
./bloody-ads 3d --status               # 看它装好没有、有没有响应
./bloody-ads 3d my_ad --at 1.5         # 每个 3D 场景先出一帧看看
./bloody-ads 3d my_ad                  # 只渲染上次之后有改动的部分
```

[Baku](https://github.com/anomalyco/baku) 会装在 `~/.local/share/baku`，不在这个文件夹里；如果你已经装过，就直接用你那一份。一个场景就是一个脚本，例如 `ads/my_ad/3d/cup.js`，在广告里登记为一个 plate：静态的用 `b.photo("cup")` 取用；设了秒数的是一串画面帧，用 `b.footage("cup", b.t)` 取用。文字、声音和检查照常叠加在上面。

渲染好的帧存放在广告的 `assets/3d/` 里，并记下一个哈希值，由脚本、用到的模型、尺寸、时长、帧率、引擎和采样数算出。同样的内容不会渲染第二遍；场景改过却没有重新渲染，`check` 会告诉你。其余内容见 [3D 指南](skills/bloody-ads/references/3d.md)（英文），里面也讲了怎样让笔记本不发烫：房间打好光，只渲染一张静态图，每帧只渲染会动的东西。

### 拿出证明

```sh
./bloody-ads check        # 先查类型，再按规则检查每种画幅、每支短片和每条音轨
./bloody-ads test         # 测试所有包，包括 vendor 里的第三方包
./bloody-ads lint
./bloody-ads verify       # 全部绘制并编码两遍：字节必须一致，否则报错
./bloody-ads probe        # 看 ffprobe 对这些 MP4 怎么说
```

`./bloody-ads rules` 会列出检查器的各项要求：安全区、对比度、在 390 px 宽的信息流里的字号、压在产品上的按钮和文字、指向空处的标注线、阅读时间、闪烁、开场与片尾、响度等等。它能证明它量得到的地方没有做坏，但判断不了创意好不好，所以总览图还是要亲眼看一看。

- **`render` 会先跑 `check`**，没通过的广告什么文件都不会输出。`render --no-check` 会照样画出来，只用来排查问题。
- **广告给自己开的豁免一律会列出来**：标为 `Detail` 的文字、有意超出画面的图片、用 `claim` 声明的区域。声明的区域还会对照实际像素检查，里面是空的就不通过。
- **9:16 为每个平台都准备了画布**：`9x16-meta`（Stories 和 Reels）、`9x16-tiktok` 和 `9x16-shorts`。单写 `9x16` 则同时避开所有平台，留给文字的空间也最小。可以在广告里列出想要的画布，也可以直接指定：`./bloody-ads contact night_train --format 9x16-meta`。

### 项目结构

| 位置 | 内容 |
|---|---|
| `src/core` | 矩形、画布与安全区、可调项、时间、场景编排 |
| `src/sound` | 音频片段、合成器、步进节奏型、混音 |
| `src/board` | 画布：文字、图片、形状、编组、场景、镜头、标记 |
| `src/check` | 各项规则，每条都配有一支违反它的广告 |
| `src/host` | 命令、审阅用的总览图、编码、验证 |
| `ads/` | 广告，每支都是一个小程序 |
| `brands/faces` | 开源字体，许可证放在旁边 |
| `vendor/` | CPU 渲染器，第三方代码 |

在 `src/` 里，每一层只认识表中排在它上面的层。`pkg` 和 `examples/` 之所以存在，是因为 vendor 里的测试要从这些路径读取文件。

## 局限

- 仅在搭载 Apple 芯片的 macOS 上测试过。编译器版本固定在 `scripts/BLOOD_SHA` 中，安装包的校验和写在 `scripts/setup` 里。其中也有 Linux 的安装包，但还没试过。
- “字节完全相同”指的是在同一台机器上、用同一个 ffmpeg。换一个 x264 构建版本，同样的画面编码出来可能不同。
- 9:16 的各个安全区，用的是他人公布的 Reels、TikTok 和 Shorts 数据；单写 `9x16` 时，取三者中最严格的边界。这些都不是我们实测的，平台也会变；来源见 [`src/core/format.blood`](src/core/format.blood)。
- 检查器不懂文字的意思：优惠数字对不上，或者漏了声明，它都不会发现。
- 它自己只画二维画面，3D 由 Baku 渲染。这时“字节完全相同”是从渲染好的帧算起：在 GPU 上重新渲染，噪点可能略有不同，所以请把这些帧和广告放在一起保存。3D 功能只在 Apple 芯片上试过。
- 文字转语音是可选功能，在本机运行：先执行一次 `voice --setup`，`./bloody-ads voice` 就能用 Kokoro 朗读英文。其他语言请自备录音，或接入你自己的语音程序。Kokoro 只在 Apple 芯片上试过。
- Blood 还很年轻，这个项目也是。以后难免会有变动。

## 致谢与许可证

[MIT](LICENSE)。第三方代码见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)。

场景、声音，以及与 Agent 协作的方式，都深受 [Bloodshot](https://github.com/anomalyco/bloodshot) 启发，但这里没有使用它的任何代码。Bloody Ads 独立于 Bloodshot，也独立于文中提到的所有平台。
