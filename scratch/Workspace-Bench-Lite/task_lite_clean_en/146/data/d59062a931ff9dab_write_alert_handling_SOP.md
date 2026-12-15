# Platform Write Alert Handling SOP

# Guide to the Write-Side Monitoring Dashboard
# Business Joint Alert Group
# Current-State Review of Write-Side Custom Alerts

# Backlog and Delay Alerts
Common alerts: "[High total latency for a certain entity index]", "[Online queue total index latency alert avg>30min]", "[High entity ingestion delay in core scenarios]"

## Step 1: Locate the Cause of the Delay

### How to use the monitoring dashboard to help locate index latency issues
First, check the total latency of the entity in the "Total Index Latency" monitoring item and determine when the latency started to increase.
Then check the four charts: "task mq backlog latency", "index_merger execution time", "doc mq backlog latency", and "id_writer execution time" to determine which part caused the increase in total latency. The first two are the most common.
[Rate Limit Monitoring]
In many cases, the backlog is caused by business-side delivery speed exceeding the rate limit. The monitoring dashboard can show which type of traffic is being limited.
Example: For a certain traffic type under rate limiting, each data item waits longer. Sustained rate limiting increases the amount of backlogged data.

## Step 2: Choose the Handling Method Based on the Cause

### Business queue backlog: "task mq backlog latency"

#### How to find the corresponding business queue
Method 1: Check the queue information in the monitoring item "Business Queue Consumption QPS"
Method 2: Use the configuration management tool to find the business queue configuration for the corresponding entity

#### How to check business queue consumption monitoring
Find the corresponding queue on the message queue platform and open the details page.
On the details page, open the relevant consumer-group monitoring under "Consumer Group & Alerts". If there is no consumer group, create one or directly check all consumer-group monitoring for the queue (consumer-group naming rule: queue name + the `_ingestion` suffix).
Note: "Retry queue monitoring" usually has no inbound or outbound traffic. It is only used when severe rate limiting causes consumption timeouts and messages enter retry. Communicate with the business side to increase the rate limit and avoid a vicious cycle.

#### Cause analysis and handling methods for business queue backlog

##### Cause 1: Business delivery speed exceeds the rate limit
Handling method:
- Confirm the impact of the delay with the business side
- Ask the business side to reduce the delivery speed or adjust the rate-limit configuration (through the configuration management tool)
- If the business side cannot reduce the delivery speed and the rate limit cannot be increased, adjust message queue parameters to mitigate the issue: increase `ConsumeTimeoutMillis` and decrease `MaxInFlight`
Note: Rate limiting must be used together with message queue SDK rate limiting to control the amount of data pulled by a single consumer instance.

##### Cause 2: Slow business APIs lead to low consumption speed
The time consumed by a node represents the time spent in the business API.
Handling method:
- Ask the business side to resolve the API performance issue
- In emergencies, increase `worker_num` or scale out service instances to improve concurrency (contact the corresponding operations team)
- Modify the entity configuration in the configuration management tool (`worker_num` defaults to 5); restart the service after adjustment for it to take effect
- After increasing it, monitor service CPU utilization (generally should not exceed 50%)

### Retry queue backlog
Corresponding monitoring: retry-traffic rate limiting

#### Cause 1: A large number of business API errors leads to retry backlog
Handling method: contact the business side for response.

#### Cause 2: Bulk data operations lead to a large number of error retries
Corresponding monitoring: bulk data consumption failures
Handling method:
- Find the relevant personnel to reduce the speed of bulk operations or resolve the error issue
- If backlog is caused by internal bulk operations, ask in the group to confirm

#### Cause 3: A service release introduced a bug
If the service release time matches the alert time, roll back immediately and assess the impact.

### Offline queue backlog
There are two types of offline delivery queues: business-custom offline queues and internal shared offline queues.

#### Business-custom offline queues
These are offline queues configured by the business through the configuration management tool. Check the queue's consumption directly.
If the consumption rate is low and downstream APIs are fully saturated by rate limiting, the data most likely entered the retry queue.

#### Internal shared offline queues
The business operates data through the legacy shared queue (no longer publicly available). Check the corresponding consumer-group monitoring (consumer-group naming rule: business queue name + `_public_offline`).
If multiple entities share a queue, backlog caused by one entity can affect others, so use Step 1 to identify the rate-limited entity.
If there is no corresponding consumer group, create one according to the naming rule and disable the backlog alert.

### doc mq backlog

#### How to find the corresponding DocMQ
Step 1: Find the entity's index cluster name in the configuration management tool
Step 2: Search the cluster name under the "Index Cluster" directory to find the corresponding `docmq` name
Step 3: Search the name under the "DocMQ" directory to view queue, rate-limit, write-stop, and other configurations

#### Cause analysis and handling methods for DocMQ backlog

##### Cause 1: Operations write stop in the data center
Contact the operations team to confirm.

##### Cause 2: Traffic increase across multiple entities causes insufficient consumption
Handling method:
- Observe whether the backlog is relieved within 5 to 10 minutes
- Temporarily scale out service instances
- Temporarily adjust the DocMQ consumption rate limit (contact the corresponding team to confirm index write pressure)

##### Cause 3: Vector-related backlog
Vector queues do not affect regular index queues. The alert can be forwarded to the corresponding team.

##### Cause 4: Single-instance issue
If `avg` is normal but `p99` is too high, refer to the single-instance handling method for business queue backlog.

# Write Failure Alerts
Common alerts: "[Alert for write failure of a certain entity: failure rate > 70%]", "[High write failure rate for a core entity]", "[Failure rate of a scenario API remains above 60%]"

## Cause 1: Business API error
Use the monitoring items "Data Build Status Code" or "API Exception" to determine this and contact the business side to investigate the API issue.

## Cause 2: Abnormal data content
Check "Data Inspection" to determine whether the data is abnormal. If abnormal, investigate the specific cause through logs.

## Cause 3: Index service error
Check the "Index Write Error" monitoring to determine whether the write failed, analyze the cause by status code, and contact the index service team if necessary.

# Alert Case Investigation Records

## case1: Online queue latency > 30min (certain entity)
Handling method: contact the corresponding team to confirm.

## case2: Online queue latency > 30min (certain core entity)
Handling method: contact the entity owner for confirmation.

## case3: Unbalanced consumption across multiple data centers
Cause: Rate limiting in a single data center causes uneven traffic distribution.
Handling method: contact the business side to increase the rate limit, or adjust the number of queues in each data center to balance traffic.

## case4: Online queue latency > 30min
Handling method: contact the corresponding team through the business joint alert group for confirmation.
