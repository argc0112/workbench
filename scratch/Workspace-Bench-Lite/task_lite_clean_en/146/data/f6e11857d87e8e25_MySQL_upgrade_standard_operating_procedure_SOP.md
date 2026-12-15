# Standard Operating Procedure (SOP) for Upgrading MySQL to NewSQL Cluster X

# 1. Overview (Overview)
This standard operating procedure (SOP) is intended to provide DBAs and relevant technical teams with clear and rigorous guidance for smoothly upgrading and migrating production MySQL databases to NewSQL Cluster X. The SOP covers the full process from preparation through execution, monitoring, and emergency handling to ensure migration safety, stability, and efficiency.
Scope:
Migration from MySQL 5.7+ to NewSQL Cluster X.
Business scenarios where primary-database write pressure is moderate (recommended QPS < 5000). For higher-load scenarios, more detailed dedicated stress testing and solution review are required.
Core Objectives:
Standardization: Unify migration procedures and reduce human error.
Controllability: Define key monitoring metrics and decision points to ensure the process is observable and controllable.
Safety: Establish complete contingency plans and rollback mechanisms to minimize business impact.

# 2. Pre-Upgrade Preparation (Pre-Upgrade Preparation)

| Resource and Compatibility Assessment | Assess the business sensitivity to database latency | Business-side adaptations have been completed to ensure read requests are not affected by latency |
| --- | --- | --- |
| Assess the current MySQL primary write QPS | Less than 1K QPS |  |
| SQL compatibility check | NewSQL Cluster X is compatible with MySQL 5.7 |  |


# 3. Standard Operating Procedures (Standard Operating Procedures)

| Step | Operation Time | Expected Impact and Monitoring Metrics | Rollback Plan | Operator | Approver |
| --- | --- | --- | --- | --- | --- |
| Verify data synchronization status [DONE] |  | Expected impact: none. Monitoring metric: confirm primary and replica data are fully caught up. | Not applicable | @TechnicianA | @TechnicianA |
| Attach the newly added NewSQL cluster instance to the replica [DONE] |  | Expected impact: increased read-response latency in Business System A and increased replication lag. Monitoring metrics: downstream failure rate of Service API A and Service API B, downstream latency, API latency, and API error-code fluctuations. | Detach the mounted NewSQL instance | @TechnicianA | @TechnicianB |
| Run automated validation [DONE] |  | Expected impact: none. Monitoring metric: confirm there are no issues in the application's core automated cases (CRUD). | Not applicable | @TechnicianB | @TechnicianB |
| Replace the replica with the NewSQL instance, and remove the original database instance from the proxy (keep the instance) [DONE] |  | Expected impact: increased read-response latency in Business System A and increased replication lag. Monitoring metrics: downstream failure rate of Service API A and Service API B, downstream latency, API latency, and API error-code fluctuations. | Put the original database instance back on the production proxy and take the NewSQL instance offline | @TechnicianA | @TechnicianB |
| Regression validation: run automated validation [DONE] |  | Expected impact: none. Monitoring metric: confirm there are no issues in the application's P0 cases (CRUD). | Not applicable | @BusinessValidator | @BusinessValidator |
| Replace the primary database with the NewSQL instance while retaining data synchronization (keep the instance) [DONE] |  | Expected impact: reduced primary-replica lag in Business System A, and some write requests may fail during the read-only period. Monitoring metrics: downstream failure rate of Service API A and Service API B, downstream latency, API latency, and API error-code fluctuations. | Switch back to the original database. The switchback will include a brief read-only period. | @TechnicianA | @TechnicianB |
| Regression validation: run automated validation [DONE] |  | Expected impact: none. Monitoring metric: confirm there are no issues in the application's P0 cases (CRUD). | Not applicable | @BusinessValidator | @BusinessValidator |
| After observing for a period of time (measured in days) and confirming rollback is unnecessary, stop primary-replica synchronization and decommission the original database instance |  |  |  | @TechnicianA | @TechnicianB |
| Configure the pre-release environment service to read from the replica [DONE] |  | Expected impact: none | Not applicable | @TechnicianB | @TechnicianB |
| Pre-release environment regression testing [DONE] |  | Expected impact: none. Monitoring metrics: confirm there are no issues in the application's P0 cases (CRUD), and automated tests pass. | Not applicable |  |  |
| Ramp production service read traffic to the replica to 1% |  | Expected impact: API response latency may increase, and replication delay may cause data to be unreadable. Monitoring metrics: downstream failure rate and latency of Service API A, API latency, error-code fluctuations, business database primary-replica lag, and Proxy/instance CPU. | Roll back the traffic configuration | @TechnicianB | @TechnicianB |
| Ramp production service read traffic to the replica to 10% |  |  |  | @TechnicianB | @TechnicianB |
| Ramp production service read traffic to the replica to 20% |  |  |  | @TechnicianB | @TechnicianB |
| Ramp production service read traffic to the replica to 50% |  |  |  | @TechnicianB | @TechnicianB |
| Ramp production service read traffic to the replica to 70% |  |  |  | @TechnicianB | @TechnicianB |
| Ramp production service read traffic to the replica to 100% |  |  |  | @TechnicianB | @TechnicianB |
| Decommission the original database instance |  | Expected impact: none. Monitoring metrics: business database SLA, primary-replica synchronization delay, API latency, and Proxy/instance CPU. | Not applicable | @TechnicianA | @TechnicianB |

Note: After switching read traffic under cascading replication delay, NewSQL primary-replica lag may briefly spike to 2 seconds or even higher. The business team must be informed of this risk in advance and confirm that read-latency-sensitive scenarios have been mitigated (such as adding cache or tolerating brief delay).

# 4. Key Monitoring Metrics (Key Monitoring Metrics)
During the entire migration window, the following metrics must be continuously monitored by designated personnel.

| Metric Category | Metric Name | Normal Range / Expected Behavior | Exception Handling |
| --- | --- | --- | --- |
| Data synchronization | Data synchronization delay | Should be 0 before traffic switch | If delay exists, inspect synchronization task details and abort migration if necessary |
| Database performance | Primary-replica database lag | May rise briefly after switching reads (>2s); after switching writes and disconnecting sync, it should recover to <1s | If delay remains high, check the NewSQL cluster status and contact the platform DBA for support |
|  | Database QPS (Read/Write) | Roughly consistent with the original MySQL load | If QPS is far below expectations, check the application connection pool or network |
|  | Database CPU / memory usage | At a healthy level (for example, <80%) | If it remains high, analyze slow queries or hotspot rows; scaling may be required |
|  | Database proxy latency | May be elevated at the beginning of the switch and then gradually decline with requests | If it stays high, inspect data distribution or contact the platform DBA |
| Application / business | Downstream service call failure rate | No significant increase | If the error rate spikes, analyze logs to determine whether it is related to the switch |
|  | Downstream call latency | Remains stable with no obvious degradation | Trigger the stop-loss mechanism if it degrades severely |
|  | API latency | Remains stable with no obvious degradation | Trigger the stop-loss mechanism if it degrades severely |
|  | API error-code fluctuations | No significant increase | If the error rate spikes, analyze logs to determine whether it is related to the switch |

# 5. Contingency Plan & Rollback Procedures (Contingency Plan & Rollback Procedures)
If a severe issue occurs and cannot be resolved quickly, immediately start the stop-loss procedure.
Trigger Conditions:
Core business metric (SLA) drops by more than the 1% threshold.
Error-code fluctuation exceeds 50% and may be data-related.
API latency increase triggers an alert.
Large-scale database-related errors occur in the application and cannot be diagnosed within 15 minutes.
A severe failure occurs in the NewSQL cluster, and the platform DBA confirms it cannot be restored quickly.
Stop-Loss Decision:
The overall migration owner, business owner, and technical owner jointly decide to start rollback immediately.
Rollback Steps:
Core principle: quickly restore the business to the original stable environment, and perform data compensation afterward.
1. Switch back read traffic: route all application read traffic back to the original MySQL replica and take the NewSQL replica offline.
2. Switch back write traffic: route all application write traffic back to the original MySQL primary and take the NewSQL primary offline.
3. Verify business recovery: observe core metrics and error rates to confirm the business has recovered.
4. Troubleshooting and postmortem: organize personnel to investigate the cause and write an incident report.
5. Data compensation: analyze dirty data in NewSQL during the rollback window, formulate a plan, and execute it.
