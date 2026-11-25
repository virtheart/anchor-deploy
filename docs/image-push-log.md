# 镜像推送记录（华为云 SWR）

本文件记录 HostBox 生产镜像的每一次推送。发版前先在这里加一行，再改 `HOSTBOX_TAG`。

## 仓库信息

| 项 | 值 |
|---|---|
| Registry | `swr.cn-north-4.myhuaweicloud.com` |
| 命名空间 | `virtheart` |
| 后端镜像 | `virtheart/hostbox-server` |
| 前端镜像 | `virtheart/hostbox-ui` |
| 目标平台 | `linux/amd64`（服务器为 x86_64） |
| 标签规则 | 与 `HOSTBOX_TAG` 完全一致，从 `0.0.1` 递增；`server` / `ui` 共用同一个版本号 |

> 本机是 Apple Silicon，`docker build` 必须显式带 `--platform linux/amd64`，否则构建出 arm64 镜像，服务器 pull 下来会 `exec format error`。

## 历史记录

| 版本 | 构建时间 | 镜像 | 远端 digest（index） | 内容 |
|---|---|---|---|---|
| 0.0.31 | 2026-11-25 19:48 | hostbox-server | `sha256:112782be91e7fee17925c60b72dc61ffe955052a4c942a4691827c22cb9326c8` | 当前工作树重建；**含迁移 `b8e4f2a7c9d1`（任务重复状态）**；个推与小米/OPPO/vivo 通道配置及协作通知路由保持配套；镜像内迁移头、平台和关键文件哈希已核验；本次只推镜像，未切换生产 tag |
| 0.0.31 | 2026-11-25 19:48 | hostbox-ui | `sha256:36208df2eb02866a2ee8cf1e8bf2e94698acdbed30287051a12ec11c11a0f448` | 推送设置页重排为个推基础配置、Android 厂商通道（小米/OPPO/vivo）和测试推送，明确后台渠道参数与 Android 构建凭证边界；类型检查、ESLint、生产构建及镜像路由冒烟通过；与 server 0.0.31 配套 |
| 0.0.30 | 2026-11-25 14:04 | hostbox-server | `sha256:2a168d523129bb9b4f5a4f139be87214fab32adf4196aba38c9f4f1f6c772267` | 个推改为创建任务后按 CID 每批 200 个下发，逐 CID 统计成功/失败并支持 token 刷新重试；后台可配小米/OPPO/vivo 通道参数，小米协作通知路由到独立 channel；迁移无变化（仍为 `f7c2a9d4e6b8`）；后端 411 项测试通过；本次只推镜像，未切换生产 tag |
| 0.0.30 | 2026-11-25 13:49 | hostbox-ui | `sha256:80231cf2161dfbb3731809dfad3c032d8d62e18d44af80b1bcecafa505c11e3f` | 个推设置页新增小米默认/协作 channel、OPPO channel/category/notify level、vivo category 与测试消息类型；类型检查、构建及页面冒烟通过；与 server 0.0.30 配套 |
| 0.0.29 | 2026-11-24 21:32 | hostbox-server | `sha256:05b1c5b04cfe656741a7315b019fc2c8771a71168dc9afcdedb46d4306651f84` | 抖音正式 `user_info` 获取与 OpenID 一致性校验；第三方登录刷新公开昵称/头像；小米号码统一复用大陆号码归一化；迁移无变化（仍为 `f7c2a9d4e6b8`）；后端 405 项测试通过；本次只推镜像，未切换生产 tag |
| 0.0.29 | 2026-11-24 21:30 | hostbox-ui | `sha256:572024570c3537e992473b787cd784e2e236760db7ee1866cf3b22a05ecde91e` | UI 无代码改动，与 0.0.28 同一 manifest，为统一 `HOSTBOX_TAG` 重打 0.0.29 标签；远端已确认 `linux/amd64` |
| 0.0.28 | 2026-11-24 18:51 | hostbox-server | `sha256:e217980072acd31a6c174508d781af8755152d5594fc1a139d28ab6166f4381a` | 小米登录手机号统一为 11 位中国大陆号码，拒绝非大陆/非法号码；沿用 OpenID 优先、同手机号直接归并规则，留存 UnionID 与含 purePhone 的原始资料；迁移无变化（仍为 `f7c2a9d4e6b8`）；后端 399 项测试通过；本次只推镜像，未切换生产 tag |
| 0.0.28 | 2026-11-24 18:56 | hostbox-ui | `sha256:572024570c3537e992473b787cd784e2e236760db7ee1866cf3b22a05ecde91e` | UI 无代码改动，与 0.0.27 同一 manifest，为统一 `HOSTBOX_TAG` 重打 0.0.28 标签；远端已确认 `linux/amd64` |
| 0.0.27 | 2026-11-23 21:28 | hostbox-server | `sha256:6227e0c7c6c55e7aa1749c5730782d65e44f683d31b6494a481685d53e440eef` | 头像接口支持 `?v=legacy` 回看版本化之前的老头像；带合法版本号时允许在生效前取图，修复首次上传审核中后台看不到待审图；迁移无变化（仍为 `f7c2a9d4e6b8`）；审核 / 头像 31 项测试通过；本次只推镜像，服务器尚未切换 tag |
| 0.0.27 | 2026-11-23 21:28 | hostbox-ui | `sha256:572024570c3537e992473b787cd784e2e236760db7ee1866cf3b22a05ecde91e` | 内容审核详情左右图固定取审核单快照，已落定记录展示「审核前 / 审核后」，修复通过后两边变成同一张头像；与 server 0.0.27 配套 |
| 0.0.26 | 2026-11-23 19:21 | hostbox-server | `sha256:74c00dc1149f0ef52c33c91844837bf5f76c5bed29fd8454f6097c0c99554ffd` | 会话设备名按市场机型展示：内置 Google Play 设备清单（`app/data/device_models.json`），`Xiaomi 25019PNF3C` 显示为「小米15 Ultra」，只在展示层转换、不回写库；迁移无变化（仍为 `f7c2a9d4e6b8`）；设备相关 15 项测试通过；与 App 1.5.2（读 `ro.product.marketname`）配套；本次只推镜像，服务器尚未切换 tag |
| 0.0.26 | 2026-11-23 19:21 | hostbox-ui | `sha256:136303fa9e7c3c93ad530f7dd6a4ad015d115344a7c9010852becd1d1a83676e` | 前端无改动，内容与 0.0.25 一致；为统一 `HOSTBOX_TAG` 重打 tag |
| 0.0.25 | 2026-11-23 18:52 | hostbox-server | `sha256:0f9f1214c5d1df56f00b861377c259981142a4dcbebad30f17fb2768a99b304b` | 人工审核超时提醒走 RabbitMQ 排队：进入人工 15 分钟提醒审核权限账号、30 分钟升级 admin（无 admin 退 superadmin），阈值后台可配；计时与去重落库；**含迁移 `f7c2a9d4e6b8`（manual_entered_at + moderation_reminders）**；补齐设置读取接口遗漏的提醒字段；380 项测试通过；本次只推镜像，服务器尚未切换 tag |
| 0.0.25 | 2026-11-23 18:52 | hostbox-ui | `sha256:533428fcff638de4d9a8eb52e49c96ff8d7cc9f20de08eaa541a75f17f7b2b6c` | 审核设置页加入工超时提醒开关与阈值（首次 15 / 升级 30 分钟，可改）；与 server 0.0.25 配套 |
| 0.0.24 | 2026-11-23 17:54 | hostbox-server | `sha256:96e1f0f754f4d1f685e2fdb6012f10e3037c9f66788eb2d5afe2eceadfc0cf8c` | 「当前焦点」AI 注解层（每条一句理由 + 0–2 条整体体检，只解释不改排序）；insights 达成口径改按当天焦点判定；**含迁移 `e7a3c1d5b9f2`（top3_annotations）**，与 App 1.5.2 配套 |
| 0.0.24 | 2026-11-23 17:54 | hostbox-ui | `sha256:737fc49a0c85e9b5348a5fb36d91644d58173dbb883394bb3902940430a4cf41` | 前端无改动，内容与 0.0.23 一致；为统一 `HOSTBOX_TAG` 重打 tag |
| 0.0.23 | 2026-11-23 17:21 | hostbox-server | `sha256:c090b6402bfc483d6a11eebc5462145af91ed932a2b7fc8f153b7dde259fec08` | 词库分类体系 + 批量导入 + 官方保留词内置；审核通过也发通知并推账号快照；随包带 Sensitive-lexicon 词表与导入脚本；**含迁移 `d4e9b2c7a8f1`（tasks.top3_on / top3_position，并行 Top3 任务）** |
| 0.0.23 | 2026-11-23 17:21 | hostbox-ui | `sha256:62c4afe4477f626de9039a87dd035e260f90b2b2eb88e5247af1f8e766c89629` | 词库页支持分类筛选（带计数）与「按分类导入词表」；试词结果分类中文显示 |
| 0.0.22 | 2026-11-23 17:01 | hostbox-server | `sha256:00ca9f834bf544167b1f2c45f270dc49a471da004e3fe314fe13c3b78b388304` | 修复「测试连接」把 `parameter invalid(reqId)` 误报为鉴权失败；探测改用随机 UUID；单独识别服务未开通/欠费 |
| 0.0.22 | 2026-11-23 17:01 | hostbox-ui | `sha256:0b7da470596f7c07888bbde430da6c537e05d9faacb566ef4e345ab07e9a8142` | 与 0.0.20 同一 manifest，仅为统一 `HOSTBOX_TAG` 重打 tag |
| 0.0.21 | 2026-11-23 16:54 | hostbox-server | `sha256:366e23be2bcfa6e1cb65bb04d305014d5084a2eebdb3663c5d70fcd423b1d124` | 阿里云调用改官方 SDK `alibabacloud_green20220302`（3.6.10）+ `*_async`；命中标签兼容 `Result`/`Results`；迁移无变化（仍为 `c3f8a1d6e2b4`） |
| 0.0.21 | 2026-11-23 16:54 | hostbox-ui | `sha256:0b7da470596f7c07888bbde430da6c537e05d9faacb566ef4e345ab07e9a8142` | 与 0.0.20 内容一致（同一 manifest），仅为统一 `HOSTBOX_TAG` 重打 tag |
| 0.0.20 | 2026-11-23 16:45 | hostbox-server | `sha256:520a0517b239d70227b1cfd5ab47095b4200765185c798cd5b55fdcbb111c5e2` | 昵称/头像三阶段审核（本地词库 → 阿里云多模态 → 人工）、审核成本台账、月度限额、`moderator` 角色；**含迁移 `b7d4e2f9a1c3` + `c3f8a1d6e2b4`** |
| 0.0.20 | 2026-11-23 16:46 | hostbox-ui | `sha256:0b7da470596f7c07888bbde430da6c537e05d9faacb566ef4e345ab07e9a8142` | 后台新增「内容审核」四页（队列 / 成本看板 / 词库 / 设置）+ 侧边栏入口；与 server 0.0.20 配套 |
| 0.0.18 | 2026-11-23 15:27 | hostbox-server | `sha256:a5b60d531448b93e5775ced6205da37c2820674c03ab30c33d5e0d5ae454fce2` | 第三方昵称入默认名、支付宝 `alipay.user.info.share`、注册 IP 记录；**含迁移 `a9f3c7e1d5b2`**，与 App 1.5.1 配套 |
| 0.0.18 | 2026-11-23 15:28 | hostbox-ui | `sha256:ca14ea8bd45792cfb00b0398e3636cf888994e08c9918b755746322da89c6eb9` | 后台用户列表/详情新增「注册 IP」；与 server 0.0.18 配套，HOSTBOX_TAG 可统一切 0.0.18 |
| 0.0.17 | 2026-11-23 15:01 | hostbox-server | `sha256:81f6f880c3ad9de09fb44bc512d27dc961ece4e33ef7c98538b1294b1c96a264` | 跨天区间任务、提醒额度按自然日、默认列表含被指派任务；**含迁移 `f2a5c8d1b7e3`** |
| 0.0.17 | 2026-11-23 15:05 | hostbox-ui | `sha256:cd91665076e13871b854767eaacee4fa62be15a9836f99e980e2e604c4a2df48` | 免费权益页/定价页同步按日额度口径；与 server 0.0.17 配套，HOSTBOX_TAG 可统一切 0.0.17 |
| 0.0.16 | 2026-11-20 18:20 | hostbox-server | `sha256:cebd8146cac44c4e67724ec5555a6cabf461b9a95a2cf421cb1eaa10a6a87906` | 安装包下载改为 302 预签名直链，内网 endpoint 自动回退中转 |
| 0.0.16 | 2026-11-20 18:20 | hostbox-ui | `sha256:87a8bda13059f8edd55af9b6d3dcc9fbecf30a6f14ea273319e378be5922dd7e` | 与 0.0.15 内容一致，仅统一发布 tag |
| 0.0.15 | 2026-11-20 17:40 | hostbox-server | `sha256:463db137c8d6f1e7ecb9317df8afd406fd40d7ed5ba196e7ee84ac25c9990295` | 安装包改为浏览器预签名直传对象存储（presign / complete），complete 校验大小与 SHA256 |
| 0.0.15 | 2026-11-20 17:40 | hostbox-ui | `sha256:87a8bda13059f8edd55af9b6d3dcc9fbecf30a6f14ea273319e378be5922dd7e` | 「App 版本」上传改为浏览器算 SHA256 + XHR 直传 + 真实进度条 |
| 0.0.14 | 2026-11-20 18:05 | hostbox-ui | `sha256:eb2475274444a43818e56d189eaf31f3e6176055313fbf141e6966156def2090` | 新增 `/privacy/embed`、`/terms/embed` 纯净版法律页（无导航/footer），供 App WebView 使用；正文与 `/privacy`、`/terms` 同源 |
| 0.0.13 | 2026-11-20 14:32 | hostbox-ui | `sha256:bbf4928c2ad268715361ce59999a3da45a26df58d1784c087fa4abb07ad64fa7` | 隐私政策补开发者信息、服务条款去掉 AI 章节（与 App 1.4.4 对齐） |
| 0.0.13 | 2026-11-20 14:52 | hostbox-server | `sha256:5583006ace0d983e3cf59d5d0a837e26d02111195d791a82ca2a9b4455b727c3` | 与 0.0.12 内容完全一致，仅补打 tag，保证 `HOSTBOX_TAG` 统一后整套 `up -d` 不会因缺 server:0.0.13 失败 |
| 0.0.12 | 2026-11-20 10:30 | hostbox-server | `sha256:5583006ace0d983e3cf59d5d0a837e26d02111195d791a82ca2a9b4455b727c3` | App 用户分组（standard/beta）、AI 接口与 AI 点数商品仅内测可用 |
| 0.0.12 | 2026-11-20 10:32 | hostbox-ui | `sha256:e2c9261c9894d891ff5d1c32c42b006b9e096f129f8bcdf99be1e8b8300f6079` | 用户管理支持分组筛选与「设为内测 / 移出内测」 |
| 0.0.11 | 2026-11-19 20:40 | hostbox-server | `sha256:75aa39c513c77f9ad792adde2b984dd85680106e2ee45b57c706963a2a45ff95` | 内置每日备份（03:30，启动补齐）、推送告警附带具体未送达原因 |
| 0.0.11 | 2026-11-19 20:41 | hostbox-ui | `sha256:9043da586059ceeda6767fc1888589fb75ea378ab94f2181893523e7199c00d4` | 与 0.0.10 内容一致，仅统一发布 tag |
| 0.0.10 | 2026-11-19 20:10 | hostbox-server | `sha256:c24244c65e48150fe022d45b781e892b63e5ae1c73b9820388eb643124308e27` | 上传安装包自动解析版本号（APK AXML / IPA Info.plist） |
| 0.0.10 | 2026-11-19 20:11 | hostbox-ui | `sha256:36423ffbd2d3129b1c0dbd8b21255f109629d124f038a2b3fc5c076a34b1c727` | 版本上传表单：版本号/构建号改为选填，按文件后缀自动切换平台 |
| 0.0.9 | 2026-11-19 19:40 | hostbox-server | `sha256:c700fea4d72ab0549093c4552a13cc109aa1a7243ade9a9e1018700e9a7f1fde` | 概览接口扩展（用户/收入/AI/反馈/版本/服务状态）、支付宝查单错误可读化 |
| 0.0.9 | 2026-11-19 19:41 | hostbox-ui | `sha256:38f6083116a898ef659d5731c6d47cb8a0ce69cb4b7f98e12bea8514db241110` | 后台概览页重设计、修复订单详情 404 链接、错误信息展示 |
| 0.0.8 | 2026-11-19 20:05 | hostbox-server | `sha256:9326fb6a7cc5ec9fa7cf3cb2df515f95f919ae685bfe24adc05e7a2fec826738` | App 版本管理（APK 上传/发布/下载）、头像改为后端流式转发 |
| 0.0.8 | 2026-11-19 20:06 | hostbox-ui | `sha256:9f34b51e9e3620264d9ef1ce4605f28bbe3b784358619d1426a4e4bef5faa890` | 后台「App 版本」页、官网下载页 Android 下载 + iOS 待发布 |
| 0.0.7 | 2026-11-19 19:12 | hostbox-server | `sha256:4d1474ed221fd316c7b306f1301f70e9d27345a9931132bf4cfa83aae736d4ae` | 支付宝 App 支付、AI 点数钱包、Pro 永久会员、免费/Pro 权益门控 |
| 0.0.7 | 2026-11-19 19:13 | hostbox-ui | `sha256:ad2782a435698ba04e47bea93392782b739e178b0cb42c2ce2b8feacb89f9539` | 支付宝支付开关、支付订单列表/详情、官网定价改为 Pro 永久 + AI 点数包 |
| 0.0.6 | 2026-11-19 14:43 | hostbox-server | `sha256:010a00aacd77abab3fd634c133827471a3278be2da03dce963f103408858db38` | 短信按业务模板下发、会员开通短信+邮件、到期巡检 |
| 0.0.6 | 2026-11-19 14:43 | hostbox-ui | `sha256:6978d89d27f712ab563055237533ace352499e5c700389879b5309e8698450bb` | 后台短信设置按业务模板逐项配 CODE 与测试发送 |
| 0.0.5 | 2026-11-19 13:15 | hostbox-server | `sha256:5de627e1d3132e416f96ccd334d970144a9e6ec820c83126ceb117adbb0895ee` | 互联登录接口、后台身份解绑 |
| 0.0.5 | 2026-11-19 13:16 | hostbox-ui | `sha256:12d04311b5cc3f7ec7e7d76d49d65058d8338e13bf659130b93d7946313c2e9c` | 后台用户详情「互联登录」卡片与解绑 |
| 0.0.4 | 2026-11-19 12:40 | hostbox-server | `sha256:47a7c7acebe8392ca5d6a43eee0271ef9489fd2c8fc14a16064f7d54328852de` | 微信开放平台登录全链路、助手接口改进 |
| 0.0.4 | 2026-11-19 12:40 | hostbox-ui | `sha256:180a1b200fac8217881dcf06e18a478879c15b45a42b54eedf24e688a6d13493` | 后台微信配置页、条款/隐私页改版 |
| 0.0.3 | 2026-11-18 21:56 | hostbox-server | `sha256:7e78c8e904dbc70cd8c1f0ee9cdd38164b826b58031cb8108b20bf14303cbb2d` | 容器内 `pg_dump` 备份、`app.cli backup` |
| 0.0.3 | 2026-11-18 22:01 | hostbox-ui | `sha256:d5d03e8c6873871f38ef9b95fed7ecb75b7eb9abe2becb59c0a0aab75c40fec2` | 同上版本的 UI 侧 |
| 0.0.2 | 2026-11-18 16:55 | hostbox-server | `sha256:49efe163edefd7ddf99a2ec2716480a3c089e93b94acabeebfd97fda1c978c8d` | 生产域名切到 `hostbox.virtheart.com` |
| 0.0.2 | 2026-11-18 16:55 | hostbox-ui | `sha256:e166a208346a17066fdcf3f408a037a23435a2bbadfe4e57487ac23acd249db6` | 同上版本的 UI 侧 |
| 0.0.1 | 2026-11-18 15:33 | hostbox-server | `sha256:f92da931a57e3f952dfcf14a3e415defaed17ca52add1ccfc23ea7d610f2a5aa` | 首个生产镜像（API + worker） |
| 0.0.1 | 2026-11-18 15:40 | hostbox-ui | `sha256:a343d45751a99c727876afecd62180fff3e2b4c723e4f20d1d01cd53e9248c4a` | 首个后台镜像 |

时间取自镜像构建时间（`docker image inspect`），完整 digest 以远端为准，可随时复查：

```bash
docker buildx imagetools inspect swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.5
docker buildx imagetools inspect swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-ui:0.0.5
```

### 0.0.31 明细

- **后端 `hostbox-server:0.0.31`**
  - digest（index）`sha256:112782be91e7fee17925c60b72dc61ffe955052a4c942a4691827c22cb9326c8`，运行 manifest `sha256:ec66b246530eb3cdddd8226101461b739c510433d4354bf84ee7fe00f1660ec5`，远端已确认 `linux/amd64`
  - **含迁移 `b8e4f2a7c9d1`（任务重复状态）**，镜像内 `alembic heads` 已确认 `b8e4f2a7c9d1 (head)`
  - 保留个推按 CID 分批下发、逐 CID 送达统计、token 刷新重试，以及小米/OPPO/vivo 后台渠道参数和小米协作 channel 路由
  - 验证：镜像内 `getui.py`、`getui_settings.py`、`push_settings.py` 和迁移文件的 SHA-256 与本地一致
- **前端 `hostbox-ui:0.0.31`**
  - digest（index）`sha256:36208df2eb02866a2ee8cf1e8bf2e94698acdbed30287051a12ec11c11a0f448`，运行 manifest `sha256:bf3b1dcec788df4d82bb1d3917f8c77950ab4a10b5abbb64c43dc14b7b023f67`，远端已确认 `linux/amd64`
  - 推送设置页分为个推基础配置、Android 厂商通道和测试推送；小米、OPPO、vivo 独立成卡片，并说明厂商凭证仍需放入 Android 构建环境
  - 验证：`npm run build`、TypeScript、目标文件 ESLint 通过；镜像内 `/virtheart/login` 与 `/virtheart/settings/push` 返回 200，构建产物包含新分组文案
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.31`，然后 `pull && up -d`；部署时确认迁移任务执行到 `b8e4f2a7c9d1`。**本次只推镜像，未切换生产 tag。**

### 0.0.30 明细

- **后端 `hostbox-server:0.0.30`**
  - digest（index）`sha256:2a168d523129bb9b4f5a4f139be87214fab32adf4196aba38c9f4f1f6c772267`，运行 manifest `sha256:87be52ea245d7386bc8aa95875ee6b0096bf43feb92f4d9c929186a556bd53f1`，远端已确认 `linux/amd64`
  - 个推发送改为 `/push/list/message` 创建任务，再按 `/push/list/cid` 每批最多 200 个 CID 下发；`is_async=false`，只把 `successed_online` / `successed_offline` 计为成功，`successed_ignore`、厂商错误和缺失状态计为失败
  - token 失效码 `10001` 在创建任务和分批发送阶段都会刷新并重试一次；CID 先去重再分批
  - 后台新增小米默认/协作 channel、OPPO channel/category/notify level、vivo category；密钥仍加密存储，接口只返回 `*_set`
  - 小米协作类通知（指派、评论、项目邀请、成员变动、邀请处理）使用协作 channel，其余通知使用默认 channel；OPPO 默认 `notify_level=1`，vivo category 统一大写
  - 镜像内 `alembic heads` 仍为 `f7c2a9d4e6b8 (head)`，**本版没有迁移**
  - 验证：后端 411 项测试通过；镜像内个推三厂商载荷冒烟通过；`getui.py`、`getui_settings.py`、`push_settings.py` 的镜像内 SHA-256 与本地一致
  - Dockerfile 增加可选 `PIP_INDEX_URL` / `UV_DEFAULT_INDEX` 构建参数，默认仍为 PyPI；本次因官方源下载停滞使用阿里云镜像完成构建，不影响运行时产物
- **前端 `hostbox-ui:0.0.30`**
  - digest（index）`sha256:80231cf2161dfbb3731809dfad3c032d8d62e18d44af80b1bcecafa505c11e3f`，运行 manifest `sha256:1b52500eadcffa541e49e770a5fe9319d1750d4602a38a9acac63493c329cccf`，远端已确认 `linux/amd64`
  - 个推设置页可填写小米两个 channel（建议 `167666` / `167667`）、OPPO channel/category/notify level、vivo category，并显示当前配置状态
  - 测试推送可选择“任务与日程提醒”或“协作任务动态”，用于验证小米不同 channel 路由
  - 验证：`npm run build`、`tsc --noEmit`、目标文件 ESLint 通过；镜像内 `/virtheart/login` 与 `/virtheart/settings/push` 均返回 200，并确认包含“小米协作渠道 ID”
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.30`，然后 `pull && up -d`；本版无迁移。部署后需在后台“推送设置”补齐个推及厂商参数，Android 构建环境填入厂商凭证后再做真机测试。**本次只推镜像，未切换生产 tag。**

### 0.0.29 明细

- **后端 `hostbox-server:0.0.29`**
  - digest（index）`sha256:05b1c5b04cfe656741a7315b019fc2c8771a71168dc9afcdedb46d4306651f84`，运行 manifest `sha256:da7d56aaf88daae4cf4656123f7fe2bc06c091097b2636e73e25b8014a5dcadc`，远端已确认 `linux/amd64`
  - 依赖与 `0.0.28` 完全一致，本版以该镜像为基础仅叠加 3 个运行时文件；镜像内代码 SHA-256 与本地一致
  - 镜像内 `alembic heads` 仍为 `f7c2a9d4e6b8 (head)`，**本版没有迁移**
  - 抖音授权码换取凭证后调用正式 `user_info` 接口，校验两次返回的 `open_id` 一致；持久化前移除 access/refresh token，仅保存公开资料
  - 第三方身份每次登录刷新公开昵称/头像，不覆盖用户自行修改的账号资料
  - 小米手机号统一复用中国大陆号码校验与归一化，`+86`、`0086`、空格和连字符均可处理，非大陆或非法号码返回 400
  - 验证：后端 405 项测试通过；Ruff 通过；镜像平台、迁移头、代码哈希及远端 digest 均已核对
- **前端 `hostbox-ui:0.0.29`**
  - digest（index）`sha256:572024570c3537e992473b787cd784e2e236760db7ee1866cf3b22a05ecde91e`，远端 manifest 已确认 `linux/amd64`
  - UI 无代码改动，与 0.0.28 同一 manifest，仅重打标签以保持前后端 `HOSTBOX_TAG` 一致
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.29`，然后 `pull && up -d`；本版无迁移。**本次只推镜像，未切换生产 tag。**

### 0.0.28 明细

- **后端 `hostbox-server:0.0.28`**
  - digest（index）`sha256:e217980072acd31a6c174508d781af8755152d5594fc1a139d28ab6166f4381a`，远端 manifest 已确认 `linux/amd64`
  - 镜像内 `alembic heads` 仍为 `f7c2a9d4e6b8 (head)`，**本版没有迁移**
  - 小米登录手机号优先取 `purePhone`，缺少时回退 `phone`，统一复用中国大陆号码校验，输出不带国家码的 11 位号码；`+86`、`0086`、空格和连字符均可归一化，非大陆或非法号码返回 400
  - 账号归并规则保持不变：先按小米 OpenID 查身份，再按归一化手机号查现有账号，命中后直接复用并登录；身份记录保存 OpenID、UnionID 与包含 `purePhone` 的完整原始资料
  - 验证：后端 399 项测试通过；本次变更文件 Ruff 通过；镜像内迁移头与手机号归一化检查通过
- **前端 `hostbox-ui:0.0.28`**
  - digest（index）`sha256:572024570c3537e992473b787cd784e2e236760db7ee1866cf3b22a05ecde91e`，远端 manifest 已确认 `linux/amd64`
  - UI 无代码改动，与 0.0.27 同一 manifest，仅重打标签以保持前后端 `HOSTBOX_TAG` 一致
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.28`，然后 `pull && up -d`；本版无迁移。**本次只推镜像，未切换生产 tag。**

### 0.0.27 明细

- **后端 `hostbox-server:0.0.27`**
  - digest（index）`sha256:6227e0c7c6c55e7aa1749c5730782d65e44f683d31b6494a481685d53e440eef`，远端 manifest 已确认 `linux/amd64`
  - 镜像内 `alembic heads` 仍为 `f7c2a9d4e6b8 (head)`，**本版没有迁移**
  - 头像读取支持 `?v=legacy`，回看版本化之前的固定 key，用于后台审核详情展示「审核前」头像
  - 带合法 32 位版本号时，即使用户当前还没有生效头像也允许取图，修复首次上传头像、审核中后台看不到待审图的问题
  - 验证：`tests/test_app_avatar.py` 与 `tests/test_moderation.py` 31 项通过；新增「审核前老人像在通过后仍可读」「首次上传待审版本可预览」2 项；ruff 通过
- **前端 `hostbox-ui:0.0.27`**
  - digest（index）`sha256:572024570c3537e992473b787cd784e2e236760db7ee1866cf3b22a05ecde91e`，远端 manifest 已确认 `linux/amd64`
  - 内容审核详情左右图不再读实时头像：左图固定取 `baseline` 版本、右图取 `payload` 待审版本，审核通过后仍保持「审核前 / 审核后」两张快照
  - 已落定记录的标签由「当前 / 待审」改为「审核前 / 审核后」
  - 验证：`tsc --noEmit` 通过；该页仅剩原有的 `set-state-in-effect` ESLint 报错，与本次无关
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.27`，然后 `pull && up -d`；本版无迁移。**本次只推镜像，服务器仍为 0.0.25。**

### 0.0.26 明细

- **后端 `hostbox-server:0.0.26`**
  - digest（index）`sha256:74c00dc1149f0ef52c33c91844837bf5f76c5bed29fd8454f6097c0c99554ffd`，远端 manifest 已确认 `linux/amd64`
  - 镜像内 `alembic heads` 仍为 `f7c2a9d4e6b8 (head)`，**本版没有迁移**
  - 设备名归一在展示层：`app/services/devices.py` 读 `app/data/device_models.json`（由 `scripts/build_device_models.py` 依据 Google Play 设备清单生成，约 1.0 MB）；品牌按中文展示（`小米15 Ultra`），查不到时原样返回；UA 属于浏览器 / 客户端标识时跳过，避免把 UA 当地址设备名
  - 覆盖位置：App「登录设备」列表（`/account/sessions`）与后台用户详情的最近会话
  - 验证：`docker run ... python -c 'display_device_name("Xiaomi 25019PNF3C")'` → `小米15 Ultra`；`tests/test_devices.py` + `tests/test_admin_ops.py` 15 项通过；ruff 通过
- **前端 `hostbox-ui:0.0.26`**
  - digest（index）`sha256:136303fa9e7c3c93ad530f7dd6a4ad015d115344a7c9010852becd1d1a83676e`，远端 manifest 已确认 `linux/amd64`
  - 无代码改动，与 0.0.25 同一套构建产物，仅为统一 `HOSTBOX_TAG` 重打 tag
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.26`，然后 `pull && up -d`；本版无迁移，不必等新的 alembic 版本号。**本次只推镜像，服务器仍为 0.0.25。**

### 0.0.25 明细

- **后端 `hostbox-server:0.0.25`**
  - digest（index）`sha256:0f9f1214c5d1df56f00b861377c259981142a4dcbebad30f17fb2768a99b304b`，远端 manifest 已确认 `linux/amd64`
  - 镜像内 `alembic heads` 输出 `f7c2a9d4e6b8 (head)`
  - 人工审核超时提醒：worker 每 10 秒扫描 `pending + manual` 且越过阈值的单，按收件人拆成 `moderation.reminder` 轻量 job 投递 RabbitMQ，worker prefetch=8 削峰；收件人在消费时回库解析，单子已判定则跳过
  - 计时与去重在数据库：`content_reviews.manual_entered_at` + `moderation_reminders` 唯一约束；迁移会把存量 `pending + manual` 单的 `manual_entered_at` 用 `updated_at` 回填，部署后老单会按实际等待时长开始提醒
  - 后台审核设置页的读取接口补齐 `manual_reminder_enabled` / `manual_reminder_reviewer_minutes` / `manual_reminder_escalation_minutes`，避免保存设置时把阈值重置为默认
  - 380 项后端测试通过
- **前端 `hostbox-ui:0.0.25`**
  - digest（index）`sha256:533428fcff638de4d9a8eb52e49c96ff8d7cc9f20de08eaa541a75f17f7b2b6c`，远端 manifest 已确认 `linux/amd64`
  - 审核设置页新增人工超时提醒开关、首次提醒分钟数、升级提醒分钟数
- **升级方式（待执行）**：改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.25`，然后 `pull && up -d`；`docker compose logs migrate` 应出现 `f7c2a9d4e6b8`。**本次只推镜像，服务器仍为 0.0.24。**

### 0.0.24 明细

- **后端 `hostbox-server:0.0.24`**
  - digest（index）`sha256:96e1f0f754f4d1f685e2fdb6012f10e3037c9f66788eb2d5afe2eceadfc0cf8c`，远端 manifest 已确认 `linux/amd64`
  - 镜像内已确认：`app/services/top3_annotations.py`、`app/models/top3_annotation.py`、迁移 `e7a3c1d5b9f2_top3_ai_annotations.py` 均在位，`py_compile` 通过
  - 注解层只解释不排序：排序仍由本地分层规则算；模型只写「每条一句理由（≤40 字）」和「0–2 条整体体检」，后者覆盖「三件超出今天剩余时间 / 三件同类 / 有更该做的事被漏掉」
  - 存储按天：`top3_annotations`（`app_user_id + day` 唯一，`reasons` 为 `{task_id: 文案}`）；**没有**往 `tasks` 加 `ai_reason` / `ai_flags`，避免换天入选覆盖旧理由
  - 生成在响应之外（BackgroundTasks）：模型未配置 / 超时 / 输出不合规落 `skipped` / `failed`，当天不重试，避免反复计费；组成变了才作废重算，仅重排序不重算
  - 开关 `TOP3_ANNOTATIONS_ENABLED` 默认开，关掉后不调模型、不写表
  - 顺带修 `insights` 三件事达成判定（`63eff40`）：改按当天焦点任务完成情况统计，列表截断不再漏掉焦点
  - **含迁移 `e7a3c1d5b9f2`**（新建 `top3_annotations` 表 + 索引），纯增量、可安全 upgrade
- **前端 `hostbox-ui:0.0.24`**
  - 无代码改动；与 0.0.23 同一套构建产物，仅为统一 `HOSTBOX_TAG` 重打 tag
- **升级方式**：

```bash
cd /opt/hostbox
sed -i 's/^HOSTBOX_TAG=.*/HOSTBOX_TAG=0.0.24/' .env.prod
docker compose -f docker-compose.prod.yml pull
docker compose -f docker-compose.prod.yml up -d
docker compose -f docker-compose.prod.yml logs migrate | tail -20   # 确认 e7a3c1d5b9f2 成功
```

  0.0.23 已跑过 `import_sensitive_lexicon.py`，本版**不需要重跑**（脚本幂等，重跑也只是全量判重）。

### 0.0.23 明细

- **后端 `hostbox-server:0.0.23`**
  - digest（index）`sha256:c090b6402bfc483d6a11eebc5462145af91ed932a2b7fc8f153b7dde259fec08`，远端 manifest 已确认 `linux/amd64`
  - 镜像内已确认：`data/sensitive-lexicon` 18 个词表（1.3 MB）+ `scripts/import_sensitive_lexicon.py`，`py_compile` 通过
  - 词库分类体系：色情 / 涉政 / 违禁 / 暴恐 / 不良 / 广告 / 宗教 / 官方保留 / 辱骂攻击 / 自定义
  - 批量导入：归一化后全表唯一 + 批内去重，丢弃单字、>64 字、抓不到主机的网址；脚本幂等
  - 官方保留词 26 条（HostBox、VirtHeart、Anchor、官方客服……）随启动幂等同步，不需要手工导入；后台 `enabled=false` 不会被推翻
  - 词条加载按「行数 + 最近更新时间」做进程内缓存，6 万词冷加载 ~440 ms、热加载 ~12 ms、单次匹配 4–6 ms
  - 审核**通过**也发 `content_moderation` 通知，并 `push_account` 推账号快照（驳回同样推，用于清「审核中」标记）
  - **含迁移 `d4e9b2c7a8f1`**（`tasks.top3_on` / `tasks.top3_position` + 索引 + 回填），来自并行的「三件事 Top3」需求；纯增量、可安全 upgrade
  - **需手工跑一次词库导入**（见下），否则库里只有 26 条官方词
- **前端 `hostbox-ui:0.0.23`**
  - 词库列表新增分类筛选，下拉项自带各分类条数
  - 新增「按分类导入词表」：上传 `.txt` 或粘贴，选分类 / 等级 / gap，返回读入 / 新增 / 重复 / 无效统计
- **升级方式**：

```bash
cd /opt/hostbox
sed -i 's/^HOSTBOX_TAG=.*/HOSTBOX_TAG=0.0.23/' .env.prod
docker compose -f docker-compose.prod.yml pull
docker compose -f docker-compose.prod.yml up -d
docker compose -f docker-compose.prod.yml logs migrate | tail -20   # 确认 d4e9b2c7a8f1 成功
docker compose -f docker-compose.prod.yml exec server python scripts/import_sensitive_lexicon.py
```

  导入脚本输出每类「读入 / 新增 / 重复 / 无效」，最后一行是合计；重复执行不会产生重复数据。

### 0.0.22 明细

- **后端 `hostbox-server:0.0.22`**
  - digest（index）`sha256:00ca9f834bf544167b1f2c45f270dc49a471da004e3fe314fe13c3b78b388304`，`linux/amd64`
  - 「审核设置 → 测试阿里云连接」误报修复：探测用全零 ReqId 被阿里云判为非法参数，返回 `parameter invalid(reqId)`，旧实现按子串 `invalid` 归类成鉴权失败
  - 探测 ReqId 改为随机 UUID；错误按「服务未开通 → 参数 → 鉴权」顺序分类
  - 参数类错误现在返回正常并说明「服务端已校验签名，仅探测请求被拒」——这本身就是 AK 有效的证据
  - `ServiceNotOpen` / 欠费单独提示，不再混成「检查 AccessKey」
  - 无迁移，`alembic heads` 仍为 `c3f8a1d6e2b4`；后端 347 项测试通过
- **前端 `hostbox-ui:0.0.22`**：与 0.0.20 同一 manifest，页面无变化。
- **升级方式**：`HOSTBOX_TAG=0.0.22` → `pull && up -d server worker`；只修后端，无需改数据库。

### 0.0.21 明细

- **后端 `hostbox-server:0.0.21`**
  - digest（index）`sha256:366e23be2bcfa6e1cb65bb04d305014d5084a2eebdb3663c5d70fcd423b1d124`，远端 manifest 已确认 `linux/amd64`
  - 阿里云内容安全改用官方 Python SDK `alibabacloud_green20220302`，签名 / Body / 超时全部由 SDK 负责，删除自实现的 ACS3-HMAC-SHA256（约 60 行）
  - 调用 `multimodal_async_moderation_async` / `describe_multimodal_moderation_result_async`，不会阻塞事件循环
  - 响应统一 `body.to_map()` 后按原始 JSON 结构解析；命中标签同时兼容 `MainData.Result`（文档写法）与 `MainData.Results`（SDK 实际输出）
  - SDK 抛错统一转 `AliyunModerationError(retryable=True)`，保持 fail-closed 行为不变
  - **无新增迁移**，`alembic heads` 仍为 `c3f8a1d6e2b4`；后端 346 项测试通过
- **前端 `hostbox-ui:0.0.21`**
  - 与 `hostbox-ui:0.0.20` 同一个 manifest（digest 相同），只是为了 `HOSTBOX_TAG` 能统一到 0.0.21 重打tag，页面内容不变。
- **升级方式**：`HOSTBOX_TAG=0.0.21` → `pull && up -d`。若已部署 0.0.20，本次只需重启 server/worker，UI 可不动。

### 0.0.20 明细

- **后端 `hostbox-server:0.0.20`**
  - digest（index）`sha256:520a0517b239d70227b1cfd5ab47095b4200765185c798cd5b55fdcbb111c5e2`，远端 manifest 已确认 `linux/amd64`
  - 昵称/头像改为**先审后生效**：提交后 `app_users` 不动，通过才切 `display_name` / `avatar_version`；pending 期间对外始终是旧值
  - 三阶段串行、每段可独立关闭：① 本地词库（命中即拒，**不建单、不占额度、不花钱**）② 阿里云 `MultimodalAsyncModeration`（`profile_text_image_detection`，worker 每 10s 轮询 `DescribeMultimodalModerationResult`）③ 人工
  - 成本台账 `moderation_calls`：按图片张数 + 字数计价，单价提交时快照，金额存整数微元；轮询记 `billed=false`
  - 月度限额：头像默认 3 次、昵称不限，后台可改；按 UTC+8 自然月计，建单即计次（被拒也算），本地拦截不计次
  - 预算保护 `degrade_manual`：超月预算自动降级为「阶段 1 + 人工」，在途单继续轮询，次月 1 日自动解除
  - 失败一律 fail-closed：AK 未配 / 超时 / 超预算 / 配图取不到 → 转人工；人工也关则按不通过并通知用户
  - 新增 `admin_users.role` 的 `moderator`（审核员，不能改配置与词库）
  - **含两个迁移：`b7d4e2f9a1c3_content_moderation.py`（新建 `content_reviews` / `moderation_calls` / `moderation_keywords` / `moderation_allowlist` 四表、`app_users.avatar_version` 与 `display_name_updated_at`、角色约束加 `moderator`）与 `c3f8a1d6e2b4_moderation_notification_kind.py`（`notifications.kind` 加 `content_moderation`）**，`up -d` 后确认 `docker compose logs migrate` 无报错；回滚镜像不会自动删表
  - 头像对象键改为 `avatars/{uid}/{version}`，旧格式 `avatars/{uid}/avatar` 仍可读；**升级后首次加载老头像不受影响**
  - 后端 343 项测试通过
- **前端 `hostbox-ui:0.0.20`**
  - 侧边栏新增「内容审核」，四个页面：审核队列（旧值/待审值并排、头像大图预览、拒绝必填理由）、成本看板（今日/本月/预算占比/30 天趋势/按用户聚合/失败明细）、词库与白名单（批量导入、启停、插字容忍、上线前试词）、审核设置（三阶段开关、阿里云 AK 与风险等级、计费单价、月度限额与预算降级）
  - 与 server 0.0.20 配套，`HOSTBOX_TAG` 统一切到 0.0.20 后走完整 `pull && up -d`。
- **部署后必做**：后台 →「内容审核 → 审核设置」填阿里云 AccessKey 并点「测试阿里云连接」。**未配置前所有提交直接转人工**（不报错，但不会走阿里云）。
- **注意默认值**：人工审核（阶段 3）默认**开启**，上线首日所有改名/换头像都会进人工队列；只想 1+2 通过即生效的话，在设置页取消勾选阶段 3。
- **词库当前为空**（本次未内置），阶段 1 暂时不拦截，建议先在「词库」页导入一批或在「试词」里验证后再上线。
- **App 端**：老版本仍可用，但看不到「审核中」提示（改名会成功提交、昵称通过后才变）；审核中提示与本月剩余次数需要 App 侧更新后才显示。

### 0.0.17 明细

- **后端 `hostbox-server:0.0.17`**
  - digest（index）`sha256:81f6f880c3ad9de09fb44bc512d27dc961ece4e33ef7c98538b1294b1c96a264`，远端 manifest 已确认 `linux/amd64`
  - 跨天区间任务：`tasks` 新增 `end_on` / `daily_reminder_time`，开始日用 `remind_at`、后续每天由服务端按用户时区生成提醒，完成后停止；列表按日期区间重叠过滤
  - 免费提醒额度改为**按自然日**计算（默认 12/天、后台可配、Pro 无限），区间任务在覆盖的每一天各占 1 个名额、创建时不预扣；超额返回 `reminder_limit_reached` 并带具体日期
  - 默认 `/api/app/tasks` 包含「我创建的」+「指派给我且我仍是项目成员的任务」
  - 项目成员代编辑任务时，提醒时刻改用**任务创建者**的时区与免打扰设置
  - 验证码真机辅助脚本 `scripts/dev_login_code.py`
  - **含迁移 `f2a5c8d1b7e3_task_date_ranges.py`（`tasks.end_on`、`tasks.daily_reminder_time`）**：`up -d` 后务必确认 `docker compose logs migrate` 无报错；本次是非破坏性加列，回滚到 0.0.16 不会自动删列
  - 后端 311 项测试通过（新增按日额度逐日验证用例）
- **前端 `hostbox-ui:0.0.17`**
  - 免费权益设置页与官网定价页同步按日额度口径：「每天 12 个任务提醒 / 不限每日提醒数量」、计数说明改为按用户时区逐日计算，不再出现旧的「3 个进行中提醒、不按自然日重置」。
  - 与 server 0.0.17 配套，`HOSTBOX_TAG` 可统一切到 0.0.17，走完整 `pull && up -d`。
- **App**：版本升至 `1.5.0+2026112301`，更新日志标题改为 `v1.5.0 · 2026-11-23`。

#### 0.0.17 完整部署（server + ui）

server / ui 均为 0.0.17，把 `.env.prod` 的 `HOSTBOX_TAG` 改成 0.0.17 后：

```bash
cd /opt/hostbox
# 编辑 .env.prod：HOSTBOX_TAG=0.0.17
docker compose -f docker-compose.prod.yml pull
docker compose -f docker-compose.prod.yml up -d
docker compose -f docker-compose.prod.yml logs migrate    # 确认迁移成功
docker compose -f docker-compose.prod.yml ps
# 验证：curl https://hostbox.virtheart.com/api/health
```

若只想先上后端、ui 暂不更新，可只 pull/up `migrate server worker`，但 ui 的按日额度文案要等下次统一部署才生效。

### 0.0.16 明细

- **后端 `hostbox-server:0.0.16`**
  - 公开下载 `GET /api/public/app/releases/latest/download` 改为 **302 跳转到预签名 GET 地址**（30 分钟有效），200MB 安装包不再经服务器出口
  - 签名里带上 `ResponseContentDisposition`，下载文件名仍是 `hostbox-x.y.z.apk`
  - 当存储 endpoint 是本机/内网地址（`localhost`、`127.*`、`10.*`、`192.168.*`、`172.16-31.*`、`.local/.internal`）时自动回退为原来的流式中转，避免浏览器打不开
  - 下载次数统计逻辑不变；无数据库迁移；后端 303 项测试通过（新增私有 endpoint 回退用例）
- **前端 `hostbox-ui:0.0.16`**
  - 与 0.0.15 内容一致，仅统一发布 tag
- 注意：直链模式下用户可从下载地址看到对象存储域名，APK 本就是公开下载，一般可接受；若以后要绑定自有域名，建议在对象存储前加 CDN

### 0.0.15 明细

- **后端 `hostbox-server:0.0.15`**
  - digest `sha256:463db137c8d6f1e7ecb9317df8afd406fd40d7ed5ba196e7ee84ac25c9990295`（index）
  - 新增 `POST /api/admin/app-releases/presign`：校验平台/版本号/构建号/后缀/大小/SHA256 后签发预签名 PUT（30 分钟有效），把 `x-amz-meta-sha256` 写进签名
  - 新增 `POST /api/admin/app-releases/complete`：对上架对象做 `HEAD`，校对大小与 metadata 里的 SHA256 一致才落库，并写审计
  - `s3_media` 新增 `presign_put_url`，`head_object` 现在返回对象 metadata
  - 原 `POST /api/admin/app-releases`（后端中转）保留，供版本号留空时自动解析安装包
  - 无数据库迁移；后端 302 项测试通过（新增 3 个直传用例）
- **前端 `hostbox-ui:0.0.15`**
  - 「App 版本」上传：填写版本号与构建号时，浏览器用 `hash-wasm` 分块计算 SHA256 → 申请预签名地址 → XHR 直传对象存储（真实百分比进度）→ 调用 complete 登记；留空版本号仍走原中转接口
  - 直传失败会提示检查存储地址是否公网可访问、存储桶是否允许跨域 PUT
- **部署前置：存储桶必须配 CORS**（否则浏览器直传会被拦）
  - AllowedOrigins: `https://hostbox.virtheart.com`
  - AllowedMethods: `PUT`
  - AllowedHeaders: `content-type, x-amz-meta-sha256`
  - ExposeHeaders: `ETag`
  - 存储设置的 endpoint 必须是浏览器可达的公网地址（内网 endpoint 无法直传）

### 0.0.11 明细

- **后端 `hostbox-server:0.0.11`**
  - digest `sha256:75aa39c513c77f9ad792adde2b984dd85680106e2ee45b57c706963a2a45ff95`（index），amd64 子 manifest `sha256:06f276e46582b353c3eab0ac5d67928829466baee312663f44fb6b0518ea1734`
  - 内置每日数据库备份：每天 03:30（Asia/Shanghai）执行；服务启动时若最近一次备份超过 24 小时会先补一次；保留 14 天。可用 `BACKUP_WORKER_ENABLED=false` 关闭
  - 推送告警改为「推送未送达」，附带最近失败记录的具体原因（个推未配置 / 无设备 / 个推返回错误），并在配置或设备问题后提示检查推送设置
  - 无数据库迁移
  - 后端 295 项测试通过（新增备份时间计算测试）
  - 部署后请删除宿主机旧的备份 crontab，避免同一天生成两份
- **前端 `hostbox-ui:0.0.11`**
  - digest `sha256:9043da586059ceeda6767fc1888589fb75ea378ab94f2181893523e7199c00d4`（index），amd64 子 manifest `sha256:11afcbd96b6ecf30b0b0dbc82437d3a80401ce3568485ff9fdaef6e6083d9666`
  - 与 0.0.10 内容一致（本次无前端代码改动），仅统一发布 tag

### 0.0.10 明细

- **后端 `hostbox-server:0.0.10`**
  - digest `sha256:c24244c65e48150fe022d45b781e892b63e5ae1c73b9820388eb643124308e27`（index），amd64 子 manifest `sha256:1d78c312859b858156505192e60de44a828042581ed7671c9dd94efdac3d840a`
  - 新增 `app/services/package_metadata.py`：从 APK 的二进制 `AndroidManifest.xml`（AXML）解析 `versionName` / `versionCode` / `package`；从 IPA 的 `Payload/*.app/Info.plist` 解析 `CFBundleShortVersionString` / `CFBundleVersion` / `CFBundleIdentifier`
  - `POST /api/admin/app-releases`：`version_name`、`build_number` 改为选填；缺省时自动解析，解析失败返回 400 并提示手动填写；只读取压缩包清单，不把安装包载入内存
  - 无数据库迁移
  - 后端 293 项测试通过；使用真实 `1.4.0+2026111903` APK 验证解析结果 `1.4.0 / 2026111903 / com.virtheart.hostbox`
- **前端 `hostbox-ui:0.0.10`**
  - digest `sha256:36423ffbd2d3129b1c0dbd8b21255f109629d124f038a2b3fc5c076a34b1c727`（index），amd64 子 manifest `sha256:11afcbd96b6ecf30b0b0dbc82437d3a80401ce3568485ff9fdaef6e6083d9666`
  - 「App 版本」上传表单：版本号/构建号改为选填，留空由服务器解析；选择文件后按 `.apk` / `.ipa` 自动切换平台
  - UI `lint`、`tsc`、`next build` 均通过

### 0.0.9 明细

- **后端 `hostbox-server:0.0.9`**
  - digest `sha256:c700fea4d72ab0549093c4552a13cc109aa1a7243ade9a9e1018700e9a7f1fde`（index），amd64 子 manifest `sha256:38389a7e83a991ef26bddab9b5ef29a97e36777816974a4df7aa394eee110944`
  - `GET /api/admin/overview` 扩展返回：`users`（总数/活跃/今日新增/近 7 天新增/Pro/永久）、`billing`（累计与今日收入、订单数、待支付、失败、近 7 天趋势、商品构成）、`assistant`（今日调用/用户、近 7 天、每日额度）、`feedback`（待处理/处理中/近 7 天解决）、`releases`（各平台最新已发布版本）、`services`（邮件/支付宝支付/对象存储/AI/推送配置状态）
  - 支付宝主动查单：`error_response` 与业务错误优先读取 `sub_code`；新增 `ACQ.TRADE_NOT_EXIST`（用户尚未支付）视为仍待支付，不再报错；私钥/公钥格式与验签失败返回可读中文提示
  - 无数据库迁移
  - 测试 293 项全部通过
- **前端 `hostbox-ui:0.0.9`**
  - digest `sha256:38f6083116a898ef659d5731c6d47cb8a0ce69cb4b7f98e12bea8514db241110`（index），amd64 子 manifest `sha256:3931ad472fa5e16fe5f4a80ea072798474bd25e34d3de3dfab9d745cad2b2689`
  - 后台概览页重设计：核心 KPI（App 用户 / Pro 会员 / 今日收入 / 今日 AI 调用）、近 7 天收入柱状图、商品构成、服务状态、待办提醒、App 版本下载量、最近操作、AI 用量
  - 修复「支付订单 → 详情」404：链接由 `/billing/{id}` 改为 `/virtheart/billing/{id}`
  - `apiJson` 支持解析后端 `{code, message}` 形式的错误详情，查单失败会直接显示支付宝返回的具体原因
  - 基于 `anchor-ui` 当前工作区（未提交改动）

### 0.0.8 明细

- **后端 `hostbox-server:0.0.8`**
  - digest `sha256:9326fb6a7cc5ec9fa7cf3cb2df515f95f919ae685bfe24adc05e7a2fec826738`（index），amd64 子 manifest `sha256:d1cd4ed6a386d6c9d121982a2e29ba0e82bcc2f3ec33d01c2e2b331b4900dcc6`
  - 新增 App 版本管理：`app_releases` 表（平台、版本号、构建号、文件名、大小、SHA256、发布状态、下载次数）
  - 管理端 `GET/POST /api/admin/app-releases`、`PATCH/DELETE /{id}`、`GET /{id}/download`（上传走私有对象存储 `releases/` 前缀，限制 1GB）
  - 公开接口 `GET /api/public/app/releases/latest`、`GET /api/public/app/releases/latest/download`（官网下载页使用）
  - 头像 `GET /api/app/avatars/{user_id}` 从 307 跳转签名地址改为后端流式转发，修复私有桶/内网 endpoint 下手机加载失败的问题
  - **含 1 个数据库迁移**：`c3d4e5f6a7b8` 新建 `app_releases`
  - 测试 293 项全部通过（新增 `tests/test_app_releases.py`）
  - 基于 `anchor-server@b46bb6b` + 未提交的版本管理/头像改动
- **前端 `hostbox-ui:0.0.8`**
  - digest `sha256:9f34b51e9e3620264d9ef1ce4605f28bbe3b784358619d1426a4e4bef5faa890`（index），amd64 子 manifest `sha256:d3c6ea5604b570c55b1aabec4f3278ab8fa2e75c3adfe56957bc91add5e28225`
  - 后台新增「App 版本」：上传 APK、发布/下架、删除、下载、下载次数
  - 官网 `/download` 新增 Android 下载卡片（读取最新已发布版本），iOS 显示「待发布」
  - 基于 `anchor-ui@2fc560c` + 未提交改动
- 部署注意：**APK 上传经过反向代理，openresty/nginx 需要放开请求体大小**（如 `client_max_body_size 512m;`），否则 200MB 安装包会返回 413。

### 0.0.7 明细

- **后端 `hostbox-server:0.0.7`**
  - digest `sha256:4d1474ed221fd316c7b306f1301f70e9d27345a9931132bf4cfa83aae736d4ae`（index），amd64 子 manifest `sha256:6b4a3d75a36337a6522d2c30ae3ff927c23c2b15361d4d12004925ee5f1ed835`
  - 支付宝 App 支付全链路：`app/services/alipay_crypto.py`（RSA2 签名/验签）、`alipay_payment.py`（`alipay.trade.app.pay` / `alipay.trade.query`）、`billing.py`（下单、行锁结算、主动查单）
  - 新增接口：`GET /api/app/billing/products`、`POST/GET /api/app/billing/orders`、`POST /api/app/billing/orders/{id}/sync`、公开回调 `POST /api/payments/alipay/notify`；后台 `GET /api/admin/billing/orders`、`GET /{id}`、`POST /{id}/sync`
  - AI 点数体系：`app/services/ai_credits.py`（免费额度 Redis 计数 + 钱包流水，plan=2 / chat=1 / breakdown=1 / brain_dump=2 / rebalance=3），新增 `GET /api/app/assistant/quota`；额度不足返回 402 `ai_quota_exhausted`
  - Pro 改为永久买断：`app_user_memberships.lifetime`，`grant_membership(lifetime=True)`，会员开通通知/短信/邮件支持永久文案
  - 免费/Pro 门控 `app/services/plan_limits.py`：免费 3 个进行中提醒、最近 7 天历史、高级统计（`/insights/weeks`、`/insights/trends`）与协作邀请需 Pro，403 `pro_required` / `reminder_limit_reached`
  - 支付宝设置新增 `payment_enabled` 开关与 `notify_url` 展示，回调路径已在 IP 限流中排除
  - **含 1 个数据库迁移**：`b7f1c2d3e4a5` 新建 `billing_orders` / `ai_credit_wallets` / `ai_credit_transactions`，`app_user_memberships` 加 `lifetime`，`membership_redemptions` 加 `billing_order_id`；`up -d` 时 `migrate` 会自动执行
  - 测试：后端 288 项全部通过（新增 `tests/test_billing.py`）
  - 基于 `anchor-server@b46bb6b` + 未提交的支付/点数改动
- **前端 `hostbox-ui:0.0.7`**
  - digest `sha256:ad2782a435698ba04e47bea93392782b739e178b0cb42c2ce2b8feacb89f9539`（index），amd64 子 manifest `sha256:a015582258c259dc79e59824ccf954e4f1aff329935a187a7f869e0f92959e95`
  - 支付宝设置页新增「App 支付」开关、支付可用性与异步通知地址展示
  - 新增后台「支付订单」列表（搜索/状态/商品筛选/分页/查单）与订单详情页（含支付宝原始通知）
  - 官网 `/pricing` 改为 Free / Pro 永久 ¥39.90 + AI 点数包（100/300/1000）
  - 基于 `anchor-ui@2fc560c` + 未提交改动
- App 端（Flutter）不走 SWR，本次单独打包 Android 正式版 `1.4.0+2026111903`（含支付宝支付、购买页、点数余额与额度引导）。

### 0.0.6 明细

- **后端 `hostbox-server:0.0.6`**
  - digest `sha256:010a00aacd77abab3fd634c133827471a3278be2da03dce963f103408858db38`（index），amd64 子 manifest `sha256:ae082e79ba0cf8e0196101a989857605ae55caf4c60075b786e0cb2b948a64ae`
  - 短信改为按业务模板下发：`app/services/sms_settings.py` 注册 `login` / `reset` / `membership_activated` / `membership_expiring` / `refund` 五个模板，存于设置项 `sms.aliyun.templates`（JSONB），老的单 `template_code` 自动当 `login` 兜底
  - 新增 `app/services/membership_notify.py`：会员开通同时下发站内通知 + 短信 + 邮件；`run_membership_expiry_scheduler` 每小时巡检，到期前 3 天提醒（去重键 `membership_expiring:<到期日>`）
  - `app/api/admin/membership.py`、`app/api/app_membership.py` 人工开通/兑换码开通统一走 `notify_membership_activated` 并 `push_account`
  - `app/api/app_password.py` 找回密码区分「账号不存在」「未绑定手机」「未绑定邮箱」三种提示
  - 后台 `POST /api/admin/settings/sms/test` 支持 `template` 参数，按模板自动填样例变量
  - **含 1 个数据库迁移**：`a3f1c7d9e2b4` 重建 `notifications.ck_notifications_kind`，允许 `kind='membership'`（后台开通会员要在通知中心留痕）。0.0.5 里没有这个迁移，`up -d` 时 `migrate` 会先执行它
  - 短信模板本身存在 `app_settings`（JSONB），不需要迁移
  - 基于 `anchor-server@b46bb6b`
- **前端 `hostbox-ui:0.0.6`**
  - digest `sha256:6978d89d27f712ab563055237533ace352499e5c700389879b5309e8698450bb`（index），amd64 子 manifest `sha256:30786e559e62df7fd0182b98bea8254c18042978bcc81de26c4434623a6960ff`
  - 短信设置页每个业务模板单独填 CODE、显示所需变量与「未配置」标签，测试短信可选模板，状态卡显示「已配置模板 n / m」
  - 基于 `anchor-ui@2fc560c`
- App 端（Flutter）不走 SWR，本次未包含；`anchor_app@38c1308` 的断网提示、骨架屏、忘记密码入口需单独打包。

### 0.0.5 明细

- **后端 `hostbox-server:0.0.5`**
  - digest `sha256:5de627e1d3132e416f96ccd334d970144a9e6ec820c83126ceb117adbb0895ee`（index），amd64 子 manifest `sha256:51a0d803520f47245d6d3c696d2de8088313857e61e6bfe80d6c43df5aa8a742`
  - 新增 `app/api/app_identities.py`：`GET /api/app/account/identities`、`POST /api/app/account/identities/{provider}/bind`、`DELETE /api/app/account/identities/{provider}`
  - 后台 `GET /api/admin/app-users/{id}` 返回 `identities` / `can_unbind_identity`，新增 `DELETE /api/admin/app-users/{id}/identities/{provider}`（审计 `app_user.identity.unbound`）
  - 新增 `app/services/oauth_profile.py`，登录建号与 App 绑定共用昵称/头像提取
  - 无数据库迁移，`app_user_identities` 表沿用 0.0.4 的迁移
  - 基于 `anchor-server@54edb44`
- **前端 `hostbox-ui:0.0.5`**
  - digest `sha256:12d04311b5cc3f7ec7e7d76d49d65058d8338e13bf659130b93d7946313c2e9c`（index），amd64 子 manifest `sha256:1a5810b6bbcfdaf2d344ebc4cbbb07cfc1d9ddd7f41f87868a1f472f0f2c694c`
  - 用户详情页新增「互联登录」卡片，可查看绑定状态并直接解绑
  - 基于 `anchor-ui@6ac2a86`
- App 端（Flutter）不走 SWR，本次未包含；App 侧「安全中心 → 互联登录」需配合本版本后端才能看到真实数据。

### 0.0.4 明细

- **后端 `hostbox-server:0.0.4`**
  - digest `sha256:47a7c7acebe8392ca5d6a43eee0271ef9489fd2c8fc14a16064f7d54328852de`（index），amd64 子 manifest `sha256:08d8ccbc59fcc956964dce983fbb1707a65ab4393a750ffc87bad5917f97fedf`
  - 新增 `app/services/wechat_settings.py`、`app/services/wechat_oauth.py`、`app/api/admin/wechat_settings.py`
  - `/api/auth/oauth/wechat/{config,login,register,bind}`，`/api/auth/oauth/providers` 返回真实 `wechat` 状态
  - `/api/admin/settings/wechat` GET/PUT（AppSecret 加密存储，不回显）
  - 助手会话接口 `app/api/app_assistant.py` / `app/services/assistant.py` 调整
  - 基于 `anchor-server@58b62f5` + 未提交的微信登录改动
- **前端 `hostbox-ui:0.0.4`**
  - digest `sha256:180a1b200fac8217881dcf06e18a478879c15b45a42b54eedf24e688a6d13493`（index），amd64 子 manifest `sha256:c70de9f2d024deef4cb864167f159ec197ee95d728102387191de75ce2f39aaa`
  - 后台「登录与第三方 → 微信」由占位改为可配置表单
  - 服务条款、隐私政策页面改版（`app/terms`、`lib/legal.ts`）
  - 基于 `anchor-ui@b7a764d` + 未提交改动
- App 端（Flutter）不走 SWR，本次未包含。

## 发布步骤

1. 构建（两个仓库分别执行，务必 `--platform linux/amd64`）：

```bash
cd anchor-server
docker build --platform linux/amd64 \
  -t swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.11 --load .

cd ../anchor-ui
docker build --platform linux/amd64 \
  -t swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-ui:0.0.11 --load .
```

2. 登录并推送：

```bash
# 凭据只放在本机 shell 环境（~/.zshrc）或 CI Secret，不要写进仓库
echo "$SWR_PASSWORD" | docker login swr.cn-north-4.myhuaweicloud.com -u "$SWR_USER" --password-stdin

docker push swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.11
docker push swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-ui:0.0.11
```

3. 核验远端 manifest 为 `linux/amd64`：

```bash
docker buildx imagetools inspect swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.11 | head -20
```

输出里应能看到 `Platform: linux/amd64`。另有 `unknown/unknown` 一条是 buildx 附带
的 provenance 证明，属正常现象，不影响拉取。

4. 改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.11`，然后：

```bash
cd /opt/hostbox
docker compose -f docker-compose.prod.yml pull
docker compose -f docker-compose.prod.yml up -d   # migrate 先跑，成功后 server/worker/ui 才起
docker compose -f docker-compose.prod.yml ps
```

5. 在下方「发布记录」追加一行（含实际时间与结果）。

## 注意事项

- **标签不可变**：已推送的 `0.0.x` 不要再覆盖推同一个 tag，方便回滚和定位线上版本。
- **pull 有同步延迟**：新 tag 刚推完立即 `pull` 偶发 `manifest unknown`，等 1–2 分钟重试即可。
- **顺序**：先 `pull` 再 `up -d`；`migrate` 失败会挡住后面所有服务启动，务必看 `docker compose logs migrate`。
- **回滚**：把 `HOSTBOX_TAG` 改回上一版再 `pull && up -d`，数据库迁移不自动回退，涉及破坏性迁移时要单独处理。
- **架构**：只在 arm64 机器上顺手 `docker build` 而不带 `--platform`，会推坏镜像；推完一定按第 3 步核验。

## 发布记录

| 时间 | 版本 | 操作人 | 结果 / 备注 |
|---|---|---|---|
| 2026-11-20 14:34 +08 | 0.0.13 | chenchun | ui 推送成功，远端 manifest 已确认 `linux/amd64`；镜像内 `/privacy` 含统一社会信用代码、`/terms` 无 AI 章节；无迁移；**服务器尚未切换 tag**（切到 0.0.13 后 `/privacy`、`/terms` 才会更新） |
| 2026-11-19 20:42 +08 | 0.0.11 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；无数据库迁移；后端 295 项测试通过；含内置每日备份，部署后删除宿主机备份 crontab；服务器尚未切换 tag |
| 2026-11-20 10:35 +08 | 0.0.12 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；迁移 `e6b7c8d9f0a1`（app_users.cohort）；后端 299 项测试通过 |
| 2026-11-19 20:12 +08 | 0.0.10 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；无数据库迁移；后端 293 项测试通过、UI `lint` / `tsc` / `next build` 通过；真实 APK 解析验证通过（1.4.0+2026111903）；服务器尚未切换 tag |
| 2026-11-19 19:42 +08 | 0.0.9 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；后端 293 项测试通过、UI `lint` / `tsc` / `next build` 通过；无数据库迁移；服务器尚未切换 tag。注意：概览页依赖新接口，server 与 ui 需同时更新 |
| 2026-11-19 20:10 +08 | 0.0.8 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；冒烟通过（server `/api/health` 200，含 `app-releases` 管理/公开路由与迁移 `c3d4e5f6a7b8`；UI `/download`、`/virtheart/login`、`/virtheart/releases` 均 200，下载页含 Android / iOS 待发布）；**含迁移 `c3d4e5f6a7b8`（app_releases），`up -d` 后确认 `docker compose logs migrate`**；上传 APK 前需确认反向代理 `client_max_body_size` 足够大 |
| 2026-11-19 19:16 +08 | 0.0.7 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；容器冒烟通过（server `/api/health` 200，镜像内确认含 `app_billing`/`alipay_notify` 路由与 `plan_limits`/`ai_credits`；UI `/`、`/virtheart/login`、`/virtheart/billing`、`/pricing` 均 200）；**含迁移 `b7f1c2d3e4a5`（billing_orders / ai_credit_wallets / ai_credit_transactions / memberships.lifetime / redemptions.billing_order_id），`up -d` 后需确认 `docker compose logs migrate` 无报错**；服务器尚未切换 tag |
| 2026-11-19 14:45 +08 | 0.0.6 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；容器冒烟通过（UI `/`、`/virtheart/login`、`/virtheart/settings/sms` 均 200；server OpenAPI 127 条路径，`SmsTestRequest` 含 `template`、`SmsSettingsView` 含 `templates`）；**含迁移 `a3f1c7d9e2b4`（notifications.kind 加 membership），`up -d` 后需确认 `docker compose logs migrate` 无报错**；服务器尚未切换 tag |
| 2026-11-19 13:16 +08 | 0.0.5 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；冒烟通过（UI `/` 与 `/virtheart/login` 均 200；server OpenAPI 127 条路径，含 4 个 `identities` 接口）；服务器尚未切换 tag |
| 2026-11-19 12:40 +08 | 0.0.4 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；容器冒烟通过（UI `/` 与 `/virtheart/login` 均 200，server OpenAPI 123 条路径含 5 个 `wechat` 接口）；服务器尚未切换 tag |
