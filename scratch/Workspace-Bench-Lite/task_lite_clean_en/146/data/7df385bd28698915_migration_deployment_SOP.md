# Service Migration Deployment SOP

# Production Cold Start

## 1.1 Target Environment Deployment

### 1.1.1 MySQL
Production database: migrate the internal database

|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Service access authorization |  | Done |
| Create migration task table 1 |  | Done |
| Create migration task table 2 |  | Done |
| Create business information table |  | Done |
| Create migration log table |  | Done |


### 1.1.2 Message Queue
Production Topic: migration event topic

|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Service read/write access authorization |  | Done |
| Configuration release |  | Done |
| Register consumer group 1 |  | Done |
| Register consumer group 2 |  | Done |
| Register consumer group 3 |  | Done |
| Register consumer group 4 |  | Done |
| Register consumer group 5 |  | Done |
| Register consumer group 6 |  | Done |
| Register consumer group 7 |  | Done |
| Register consumer group 8 |  | Done |


### 1.1.3 Redis
Production Redis cluster: migration-dedicated cluster
Service read/write access authorization


### 1.1.4 Service APIs
ACL application

| Service API | Method | Estimated Completion Time | Completed |
| --- | --- | --- | --- |
| Target Service 1 | Create group API |  |  |
| Update group API |  |  |  |
| Add member API |  |  |  |
| Delete member API |  |  |  |
| Get member API |  |  |  |
| Batch query API |  |  |  |
| Get group settings API |  |  |  |
| Target Service 2 | Get user shortcut API |  |  |
| Clear shortcut API |  |  |  |
| Update shortcut API |  |  |  |
| Target Service 3 | Get contact API |  | done |
| Set contact API |  | done |  |
| Target Service 4 |  |  |  |
| Target Service 5 | Mapping query API |  |  |
| Target Service 6 |  |  |  |
| Target Service 7 |  |  |  |
| Target Service 8 |  |  |  |
| Target Service 9 |  |  |  |
| Target Service 10 |  |  |  |

Service deployment
Deployment strategy:
Deploy two clusters for the migration service:
Shared cluster: used to handle query traffic for ID mapping from external business lines to the target environment
Migration-dedicated cluster: used to handle business migration scheduling (scheduled tasks) and execution (message consumption)
Newly deploy migration-dedicated clusters for other existing production services to receive traffic triggered by upstream migration services

Advantages:
Improve release agility and shorten the cycle
Support independent releases and reduce migration risks to online business
Isolate migration traffic and avoid affecting formal production clusters
Note: Newly created clusters for existing services must be evaluated for disabling scheduled tasks, message consumption, and similar items to avoid stability issues.

Service cluster deployment checklist [To be completed]:

|  | Does it require changes to disable tasks | Estimated Completion Time | Completed |
| --- | --- | --- | --- |
| Migration service shared cluster (resource spec) | No, new service |  |  |
| Migration service dedicated cluster (resource spec) | No, new service |  |  |
| Target Service 1 dedicated cluster (resource spec) | No, APIs are isolated |  |  |
| Target Service 2 dedicated cluster (resource spec) | No, consumption not started |  |  |
| Target Service 3 dedicated cluster (resource spec) | No |  | done |
| Target Service 4 dedicated cluster (resource spec) | Yes, isolated consumer cluster |  | Done |
| Target Service 5 dedicated cluster (resource spec) | Yes, isolated consumer cluster |  | Done |

API timeout configuration
Adjust default timeouts for some APIs:

|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Create group API 5s |  |  |
| Add member API 3s |  |  |
| Update group API 5s |  |  |
| Delete member API 3s |  |  |
| Get contact API 3s |  |  |
| Set contact API 3s |  |  |


## 1.2 Source Environment Deployment

### 1.2.1 MySQL
|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Isolated deployment of source system database |  |  |
| Internal database resource isolation |  |  |
| Schema synchronization |  |  |


### 1.2.2 Redis
|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Deploy migration-dedicated cluster |  |  |


### 1.2.3 Service APIs
Complete isolated cluster deployment for the following services (resource isolation):

|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Target Service 1 dedicated cluster (resource spec) |  |  |
| Target Service 2 dedicated cluster (resource spec) |  |  |
| Target Service 3 dedicated cluster (resource spec) |  |  |
| Target Service 4 dedicated cluster (resource spec) |  |  |
| Target Service 5 dedicated cluster (resource spec) |  |  |
| Migration service dedicated cluster (resource spec) |  |  |


## 1.3 Migration Start Procedure
Overall, it is divided into three stages:
Rate-limit configuration -> task startup -> rate ramp-up

### Rate-limit configuration
Target environment consumer-group rate limits:

|  | Estimated Completion Time | Completed |
| --- | --- | --- |
| Create-group consumer group 0.4 qps |  | Done |
| Update-group consumer group 1 qps |  | Done |
| Shortcut consumer group 0.5 qps |  | Done |
| Contact consumer group 0.5 qps |  | Done |
| File-success consumer group 1 qps |  | Done |
| File-start consumer group 1 qps |  | Done |
| Change-event consumer group 1 qps |  | Done |
| Group-avatar consumer group 1 qps |  | Done |

Target environment business rate limits:

| Service API |  | Estimated Completion Time | Completed |
| --- | --- | --- | --- |
| Target Service 1 | Create group API (15 QPS per data center) |  |  |
| Add member API (15 QPS per data center) |  |  |  |
| Update group API (15 QPS per data center) |  |  |  |
| Delete member API (10 QPS per data center) |  |  |  |
| Get member API (20 QPS per data center) |  |  |  |
| Batch query API (20 QPS per data center) |  |  |  |
| Get group settings API (20 QPS per data center) |  |  |  |
| Target Service 2 | Update API (1000 tps + 500 burst per cluster) |  |  |
| Get shortcut API (5 qps + 5 burst per cluster) |  |  |  |
| Clear shortcut API (5 qps + 5 burst per cluster) |  |  |  |
| Update shortcut API (5 qps + 5 burst per cluster) |  |  |  |
| Target Service 3 | Get contact API (cluster rate limit 50 QPS) |  | done |
| Set contact API (cluster rate limit 50 QPS) |  | done |  |
| Target Service 4 | All traffic controlled by an internal service |  |  |
| Target Service 5 | Consumption speed 100 QPS + bandwidth limit |  |  |

Source environment cluster rate-limit configuration:

### Start tasks
Start log monitoring in the source environment:
Log consumption starts automatically after migration service deployment, and the listening scope is controlled by a configuration whitelist.
Configuration key: list of tenants that support migration
Configuration content: `{{tenant_1}},{{tenant_2}},...`
Observation: logs show keywords indicating successful consumption

Initialize group migration tasks in the target environment:
Start initialization of existing-group tasks, run only once
Configuration key: group migration initialization config
Configuration content [To be completed]:
```
{
  "enable": true,
  "start_timestamp": 0,
  "cursor_key": "group_cursor",
  "interval_second": 99999999,
  "page_limit": 100
}
```
Observation: monitoring metrics are normal, and writes to the task table meet expectations

Initialize user migration tasks in the target environment:
Start initialization of existing-user tasks and periodically poll new users
Configuration key: user migration initialization config
Configuration content [To be completed]:
```
{
  "enable": true,
  "start_timestamp":0,
  "cursor_key":"user_cursor",
  "page_limit":50
}
```
Observation: monitoring metrics are normal, and writes to the task table meet expectations

Start incremental event synchronization in the target environment:
Periodically pull incremental events from the source environment and update task status
Configuration key: incremental event sync config
Configuration content [To be completed]:
```
{
  "enable":true,
  "start_timestamp":0,
  "cursor_key":"event_cursor",
  "interval_second":180,
  "page_limit":50,
  "max_retry_times":3,
  "cursor_expire":9999999
}
```
Observation: periodic metrics are normal

Start incremental group update tasks in the target environment:
Process incremental changes for already migrated groups
Configuration key: group incremental update config
Configuration content [To be completed]:
```
{
  "enable":true,
  "start_timestamp":0,
  "cursor_key":"incremental_cursor",
  "page_limit":50
}
```
Observation: metrics are normal, and downstream service requests meet expectations

Start group-creation tasks in the target environment:
Migrate source-environment groups to the target environment
Configuration key: group creation task config
Configuration content [To be completed]:
```
{
  "enable":true,
  "start_timestamp":0,
  "cursor_key":"group_creation_cursor",
  "page_limit":50
}
```
Observation: metrics are normal, and downstream service requests meet expectations

Start user migration tasks in the target environment:
Migrate user shortcuts and contacts
Configuration key: user migration task config
Configuration content [To be completed]:
```
{
  "enable":true,
  "start_timestamp":0,
  "cursor_key":"user_migration_cursor",
  "page_limit":50
}
```
Observation: metrics are normal, and downstream service requests meet expectations

### Migration rate ramp-up
Group migration rate: initial 2 QPS -> target 20 QPS

| Rate | Observation Duration | Completed | Observation Passed |
| --- | --- | --- | --- |
| 2 QPS | 4h during peak period |  |  |
| 5 QPS | 4h during peak period |  |  |
| 10 QPS | 4h during peak period |  |  |
| 15 QPS | 4h during peak period |  |  |
| 20 QPS | 4h during peak period |  |  |

Focus area: downstream link load

### Checklist

|  | Estimated Completion Time | Completed | Observation Duration | Passed |
| --- | --- | --- | --- | --- |
| Target environment consumer-group rate-limit configuration |  |  |  |  |
| Target environment business rate-limit configuration |  |  |  |  |
| Source environment cluster rate-limit configuration |  |  |  |  |
| Source environment log monitoring started |  |  | / |  |
| Target environment group initialization tasks |  |  | 30min |  |
| Target environment user initialization tasks |  |  | 30min |  |
| Target environment incremental event sync |  |  | 1h |  |
| Target environment group incremental update |  |  | 2h |  |
| Target environment group creation tasks |  |  | 2h |  |
| Target environment user migration tasks |  |  | 2h |  |
| Consumer-group rate ramp-up |  |  |  |  |


# Production Operations

## 2.1 Monitoring Dashboard
Migration monitoring dashboard [To be completed]
Core-scenario stability dashboard for the target environment
Source environment dashboard [To be added]

## 2.2 Migration Traffic Control
Support controlling traffic by group, user, and file through configuration
Configuration key: global switch
Configuration format:
```
{
  "disable_group_migration":false,
  "disable_user_migration":false,
  "disable_file_migration":false
}
```
Effect: stop generating corresponding tasks; already released tasks are ignored directly

## 2.3 Migration Reconciliation

### Start group migration reconciliation

### Failed task repair
```
