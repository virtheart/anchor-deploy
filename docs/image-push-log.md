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
  -t swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.6 --load .

cd ../anchor-ui
docker build --platform linux/amd64 \
  -t swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-ui:0.0.6 --load .
```

2. 登录并推送：

```bash
# 凭据只放在本机 shell 环境（~/.zshrc）或 CI Secret，不要写进仓库
echo "$SWR_PASSWORD" | docker login swr.cn-north-4.myhuaweicloud.com -u "$SWR_USER" --password-stdin

docker push swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.6
docker push swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-ui:0.0.6
```

3. 核验远端 manifest 为 `linux/amd64`：

```bash
docker buildx imagetools inspect swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-server:0.0.6 | head -20
```

输出里应能看到 `Platform: linux/amd64`。另有 `unknown/unknown` 一条是 buildx 附带
的 provenance 证明，属正常现象，不影响拉取。

4. 改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG=0.0.6`，然后：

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
| 2026-11-19 14:45 +08 | 0.0.6 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；容器冒烟通过（UI `/`、`/virtheart/login`、`/virtheart/settings/sms` 均 200；server OpenAPI 127 条路径，`SmsTestRequest` 含 `template`、`SmsSettingsView` 含 `templates`）；**含迁移 `a3f1c7d9e2b4`（notifications.kind 加 membership），`up -d` 后需确认 `docker compose logs migrate` 无报错**；服务器尚未切换 tag |
| 2026-11-19 13:16 +08 | 0.0.5 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；冒烟通过（UI `/` 与 `/virtheart/login` 均 200；server OpenAPI 127 条路径，含 4 个 `identities` 接口）；服务器尚未切换 tag |
| 2026-11-19 12:40 +08 | 0.0.4 | chenchun | server / ui 均推送成功，远端 manifest 已确认 `linux/amd64`；容器冒烟通过（UI `/` 与 `/virtheart/login` 均 200，server OpenAPI 123 条路径含 5 个 `wechat` 接口）；服务器尚未切换 tag |
