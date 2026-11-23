# anchor-deploy

Anchor 的本地基础设施。只包含数据库与中间件，不包含 API / worker / Next.js。

## 端口

| 服务 | 容器内 | 宿主机 |
|---|---|---|
| PostgreSQL 18 | 5432 | 127.0.0.1:5433 |
| Redis 8 | 6379 | 127.0.0.1:6379 |
| Meilisearch | 7700 | 127.0.0.1:7701 |
| RabbitMQ AMQP | 5672 | 127.0.0.1:5672 |
| RabbitMQ 控制台 | 15672 | 127.0.0.1:15672 |

> 本机旧项目已占用 5432 和 7700，所以新环境使用 5433 / 7701，互不干扰。

## 使用

```bash
cd anchor-deploy

docker compose up -d
docker compose ps
docker compose logs -f postgres
```

停止但保留数据：

```bash
docker compose down
```

删除数据（谨慎）：

```bash
docker compose down -v
```

## 连接信息

见 `.env`。默认开发账号：

- PostgreSQL：`anchor / anchor_dev_pg_2026`，库名 `anchor`
- Redis：密码 `anchor_dev_redis_2026`
- Meilisearch：`http://127.0.0.1:7701`，master key 见 `.env`
- RabbitMQ：`anchor / anchor_dev_rabbit_2026`，vhost `anchor`
  - 控制台：http://127.0.0.1:15672

这些凭据只允许用于本机开发，生产部署必须全部替换。

## 常驻服务（macOS / launchd）

API 与索引 worker 由用户级 LaunchAgent 托管，不依赖终端会话：

```bash
./ops/install-host-services.sh   # 安装并启动 com.anchor.api / com.anchor.worker / com.anchor.backup
launchctl print gui/$(id -u)/com.anchor.api | head
tail -f ~/Library/Logs/anchor-api.log
tail -f ~/Library/Logs/anchor-worker.log
```

- `com.anchor.api`：`uvicorn app.main:app` 监听 `127.0.0.1:8000`，`KeepAlive`，无 `--reload`。
- `com.anchor.worker`：`python -m app.worker`，消费 RabbitMQ `anchor.jobs` 并维护 Meilisearch 索引；启动时自动建索引并在索引为空而库中有数据时全量重建。
- `com.anchor.backup`：每天 03:30 执行 `ops/backup.sh`，`pg_dump` 到 `backups/`（保留 14 天），并在 API 日志超过 20MB 时轮转。
- 容器日志使用 `json-file`，单文件 10MB × 3。

## 生产备份（docker-compose.prod.yml）

生产 API 镜像自带与 PostgreSQL 18 匹配的 `pg_dump`，备份写入 `hostbox_backups` 卷（容器内 `/backups`），后台「搜索与运维」页可以看到备份列表并手动执行。

API 进程已内置每日备份：每天 **03:30（Asia/Shanghai）** 自动执行一次，服务启动时如果发现最近一次备份超过 24 小时会先补一次。**不再需要宿主机 crontab**，请把之前配置的备份 cron 删除，避免同一天生成两份。

- 关闭内置备份：设置 `BACKUP_WORKER_ENABLED=false`
- 备份文件命名 `anchor-YYYYmmdd-HHMMSS.dump`，自动保留 14 天
- 导出到宿主机：`docker compose cp server:/backups ./backups-$(date +%F)`
- 恢复：`docker compose exec -T postgres pg_restore -U hostbox -d hostbox --clean --if-exists < anchor-xxx.dump`（先停 server/worker）

## 镜像发布

生产镜像推送到华为云 SWR：`swr.cn-north-4.myhuaweicloud.com/virtheart/hostbox-{server,ui}`，
版本由 `HOSTBOX_TAG` 统一控制。

- **推送记录（含各版本 digest、复现命令、注意事项）：[`docs/image-push-log.md`](docs/image-push-log.md)**
- 每次发版先在记录里加一行，再改服务器 `/opt/hostbox/.env.prod` 的 `HOSTBOX_TAG`，最后 `pull && up -d`。
- 本机是 Apple Silicon，构建时必须带 `--platform linux/amd64`。
