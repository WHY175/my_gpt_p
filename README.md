# QA Automation Platform Final Edition

一个适合中小团队的自动化测试程序集成平台，采用前后端分离架构，包含：

- 前端：React + Vite，双实例
- 后端：FastAPI，双实例
- 前后端各自 Nginx 负载均衡
- MySQL 数据存储
- Redis 会话与限流
- SQL 迁移机制
- ELK 日志链路（Filebeat + Logstash + Elasticsearch + Kibana）
- Prometheus + Grafana 监控
- 接口级监控面板预置
- 错误率、状态码分布、请求方法分布、实例级 QPS、进行中请求数
- Kibana Fleet 已禁用，避免无关插件报错
- 请求 Trace ID 已接入响应头与应用日志

## 一、目录结构

```text
backend/        后端服务
frontend/       前端服务
nginx/          前后端负载均衡配置
prometheus/     监控采集配置
grafana/        数据源与面板预置
kibana/         Kibana 配置
logstash/       日志处理管道
filebeat/       日志采集配置
runtime/        应用日志与临时目录挂载
docker-compose.yml
```

## 二、构建与启动

首次启动：

```bash
docker-compose up --build -d
```

如需完整重建前后端与监控组件：

```bash
docker-compose down
docker-compose up --build -d
```

查看状态：

```bash
docker ps -a
```

查看关键日志：

```bash
docker logs --tail 100 qa-backend1
docker logs --tail 100 qa-backend2
docker logs --tail 100 qa-backend-lb
docker logs --tail 100 qa-filebeat
docker logs --tail 100 qa-logstash
docker logs --tail 100 qa-prometheus
docker logs --tail 100 qa-grafana
docker logs --tail 100 qa-kibana
```

## 三、访问地址

前端与后端：

- 前端首页：`http://127.0.0.1`
- 后端 Swagger：`http://127.0.0.1:8080/docs`
- 后端健康检查：`http://127.0.0.1:8080/healthz`
- 后端指标：`http://127.0.0.1:8080/metrics`

监控与日志平台：

- Prometheus：`http://127.0.0.1:19090`
- Grafana：`http://127.0.0.1:3000`
- Kibana：`http://127.0.0.1:5601`
- Elasticsearch：`http://127.0.0.1:9200`

Grafana 默认账号：

- 用户名：`admin`
- 密码：`admin`

## 四、默认业务账号

系统初始化默认账号：

- `admin / admin123`
- `alice / alice123`
- `bob / bob123`
- `carol / carol123`

其中：

- `admin` 为超级管理员
- 其他账号属于不同组，权限由组聚合

## 五、MySQL 连接信息

- Host：`127.0.0.1`
- Port：`3306`
- User：`root`
- Password：`root`
- Database：`qa_platform`

## 六、主要功能

- JWT 登录
- Redis 会话
- RBAC：用户 / 组 / 权限
- 接口项目配置
- 接口测试用例配置
- Python 脚本辅助执行
- SQL 迁移机制
- Prometheus 指标采集
- Grafana 可视化
- ELK 日志采集与查询
- 接口级调用量与耗时监控
- 错误率与状态码分布监控
- 实例级流量监控
- Trace ID 日志关联

## 七、主要接口

认证：

- `POST /api/v1/auth/login`
- `POST /api/v1/auth/logout`

测试平台：

- `GET /api/v1/testing/projects`
- `POST /api/v1/testing/projects`
- `GET /api/v1/testing/cases`
- `POST /api/v1/testing/cases`
- `POST /api/v1/testing/script/run`

管理后台：

- `GET /api/v1/admin/users`
- `POST /api/v1/admin/users`
- `GET /api/v1/admin/groups`
- `POST /api/v1/admin/groups`
- `GET /api/v1/admin/permissions`
- `POST /api/v1/admin/users/groups`
- `POST /api/v1/admin/groups/permissions`

示例接口：

- `GET /api/v1/demo/info`
- `GET /api/v1/demo/slow`
- `GET /api/v1/demo/error`

## 八、日志平台使用方法

宿主机日志目录：

```text
runtime/logs/app1/
runtime/logs/app2/
```

日志流向：

```text
backend file logs
  -> filebeat
  -> logstash
  -> elasticsearch
  -> kibana
```

Kibana 使用方法：

1. 打开 `http://127.0.0.1:5601`
2. 进入 Discover
3. 创建 Data View
4. 索引模式填写：`qa-platform-logs-*`
5. 创建后即可查询日志

常用 KQL 示例：

```text
message : "trace_id="
message : "status=500"
message : "/healthz"
message : "/api/v1/testing/projects"
message : "/api/v1/demo/error"
```

说明：

- 每个请求会自动生成 `trace_id`
- 响应头中会带 `X-Trace-Id`
- 应用日志中也会写入相同 `trace_id`
- 可用于接口调用与日志排查关联

## 九、监控平台使用方法

Prometheus 可直接查询：

- `up`
- `http_requests_total`
- `http_request_duration_seconds_bucket`
- `http_requests_inprogress`

Grafana 登录后默认已接入 Prometheus 数据源，并预置面板：

- `QA Platform Overview`

当前面板包含：

- 系统总 QPS
- 系统整体 P95
- 每个接口的 QPS
- 每个接口的 P95
- 错误率
- 状态码分布
- 请求方法分布
- 后端实例健康数量
- Prometheus 抓取状态
- 每个实例的 QPS
- 进行中请求数
- 接口调用总量 Top 排行
- 慢接口 P95 Top 排行

建议你测试这些地址来观察面板变化：

- `GET /healthz`
- `GET /api/v1/demo/info`
- `GET /api/v1/demo/slow`
- `GET /api/v1/demo/error`

## 十、数据库迁移机制

目录：

```text
backend/migrations/
```

启动时后端会：

1. 创建 `schema_migrations`
2. 按文件名顺序执行未执行过的 `.sql`
3. 记录已执行版本
4. 再执行默认种子逻辑

新增迁移示例：

```text
backend/migrations/004_add_report_table.sql
```

内容例如：

```sql
CREATE TABLE IF NOT EXISTS test_reports (
    id INT PRIMARY KEY AUTO_INCREMENT,
    case_id INT NOT NULL,
    status VARCHAR(32) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

然后执行：

```bash
docker-compose up --build -d
```

无需清库。

## 十一、常见排查

`8080/docs` 出现 502 时，优先检查：

```bash
docker logs --tail 100 qa-backend1
docker logs --tail 100 qa-backend2
docker logs --tail 100 qa-backend-lb
```

Grafana 没数据时，检查：

```text
http://127.0.0.1:8080/metrics
http://127.0.0.1:19090/targets
```

Kibana 没日志时，检查：

```bash
docker logs --tail 100 qa-filebeat
docker logs --tail 100 qa-logstash
docker logs --tail 100 qa-elasticsearch
```

并确认 `runtime/logs/app1`、`runtime/logs/app2` 中已有日志文件。

## 十二、上线前建议

- 修改 MySQL root 密码
- 修改 Grafana 默认密码
- 修改 JWT_SECRET
- 将前端 API 地址调整为统一域名或相对路径代理
- 对脚本执行模块增加更严格沙箱隔离
- 需要更完整链路追踪时，可后续引入 OpenTelemetry + Tempo / Jaeger
