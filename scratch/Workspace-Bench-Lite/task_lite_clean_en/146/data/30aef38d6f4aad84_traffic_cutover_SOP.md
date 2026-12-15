# Project X | B2B Tenant GEO Traffic Cutover SOP [Final]

# Issue Log During Cutover
Execution and issue-record document for the traffic cutover

# Cutover Timeline
Operation plan & record: general cutover operations guide document

# Cutover Tenant IDs (approximately 17000+N tenant IDs)

## Low-Traffic Stage - Corresponds to Section 5.1

## Full-Traffic Stage - Corresponds to Section 5.2
Total:
Temporary table: corresponding temporary table
Tenant list: tenant migration checklist document

# Monitoring URLs

| Business Line | POC | Monitoring URL |
| --- | --- | --- |
| Dashboard | Business owner | Corresponding monitoring platform dashboard. For more information, see the monitoring guide document |
| Official Website | Business owner | Corresponding monitoring platform dashboard |
| admin | Business owner | Corresponding business monitoring dashboard |
| LGW | Business owner | Corresponding monitoring platform dashboard |
| Product Y Application | Business owner | Corresponding monitoring platform dashboard |
| CCM | Business owner | Corresponding monitoring platform dashboard |
| Mail Service | Business owner | Corresponding monitoring platform dashboard |
| Open Platform | Business owner | Corresponding monitoring platform dashboard |
| Base | Business owner | Corresponding monitoring platform dashboard |


# 0. Attendance by All Participants (specified time window)
Attendance must be completed within the required time window, using cutover meeting access as the criterion. All relevant personnel must attend on time. If leave is needed, request it in advance. Irrelevant personnel should leave the group.

# Preparations Before Cutover (specified time window; complete in advance, check only during the meeting)

## Traffic observation
All data synchronization tasks are complete, traffic is stable, and data comparison is consistent.

### Data synchronization readiness gate
Provide a report showing 100% completion for all synchronization tasks.

| Task | POC | Is Historical Sync Complete | Is Incremental Sync Complete | Historical Migration Completion Report | Incremental Sync Link Latency Report |
| --- | --- | --- | --- | --- | --- |
| All | Owner A | Yes | Yes | Corresponding progress document | Corresponding monitoring screenshot |


### Readiness gate for heterogeneous search index build completion (filled by business team)
For scenarios where the business fully builds a heterogeneous search index, the business team must confirm completion on its own. This is not required for incremental build scenarios.

| Business Line | DB Type | Database Name | POC | DDL | Drill Ready | Build Completed |
| --- | --- | --- | --- | --- | --- | --- |
| Search | ES | - | Owner B | Specified time before cutover | Yes (validation completed) | Yes |


### Data comparison readiness gate
Historical data comparison consistency rate is 100%, and the previous-cycle consistency rate for incremental data comparison is 100%.
Corresponding comparison progress document; dashboard: corresponding monitoring dashboard

| Task | POC | Is Historical Comparison Task Complete | Is Consistency Rate 100% | Conclusion Report | Is Incremental Comparison Complete | Is Previous-Cycle Consistency Rate 100% | Conclusion Report |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Database comparison | Owner C | Yes | Yes | See dashboard | Yes | Yes | See dashboard |


## Business preparation actions
Each business line completes cutover preparation work.

## Metadata preparation actions
### Reconciliation for filling missing metadata fields
| Task | Comparison Task | POC | Historical Comparison Complete | Historical Consistency Rate 100% |
| --- | --- | --- | --- | --- |
| Model field completion | Corresponding reconciliation table | Owner D | Yes | Yes |
| Tenant information completion | Corresponding reconciliation table | Owner D | Yes | Yes |


### Metadata comparison readiness gate
| Task | Comparison Task URL | POC | Historical Comparison Complete | Historical Consistency Rate 100% |
| --- | --- | --- | --- | --- |
| Entity metadata comparison | Corresponding reconciliation table | Owner D | Yes | Yes |
| Tenant metadata comparison | Corresponding reconciliation table | Owner D | Yes | Yes |


### Cache invalidation for migrated entities
Batch update cache expiration time for related tenant entities.

| Task Item | POC | Reviewer | Script URL | Does Effect Meet Expectations |
| --- | --- | --- | --- | --- |
| Entity cache invalidation | Owner E | Owner F | Corresponding script URL |  |


### Forced fallback-to-origin configuration for special entities
Enable forced fallback-to-origin configuration for metadata access to specified entities.

| Task Item | POC | Reviewer | Configuration URL | Release Completed |
| --- | --- | --- | --- | --- |
| Forced fallback-to-origin configuration | Owner G | Owner H | Corresponding configuration platform |  |


## Project-team cutover configuration preparation actions
Tenant list calibration, configuration information review, cache strategy adjustment, and so on.

| Task Item | POC | Reviewer | URL | Does Effect Meet Expectations |
| --- | --- | --- | --- | --- |
| Tenant list calibration | Owner I | Owner J | Corresponding group notification |  |
| Configuration information review | Owner I | Owner K | Corresponding configuration platform |  |
| Cache strategy adjustment | Owner G | Owner L | Corresponding configuration platform | Enabled |


## Pre-test preparation for tenant cutover testing
Complete pre-cutover verification for test tenants.


# Tenant forced logout (specified time window)

## Tenant status change (estimated duration)
Set tenant status to "logging out users".

| Task Item | Operator | Reviewer | Configuration URL | Operation Completed | Verification Method | Acceptance Completed |
| --- | --- | --- | --- | --- | --- | --- |
| Set tenant status to logging out users | Operator A | Reviewer A | Corresponding configuration platform |  | Configuration review + monitoring verification |  |


## IAM forced logout (estimated duration)
Trigger tenant forced logout and verify the result.

| Task Item | Operator | Reviewer | Operation URL | Operation Completed | Acceptance Content | Acceptance Completed |
| --- | --- | --- | --- | --- | --- | --- |
| Trigger forced-logout API | Operator A | Reviewer B | Corresponding operations platform |  | Verify session invalidation |  |


## Forced logout / login ban acceptance (estimated duration)
### IAM login-ban and forced-logout acceptance
| Task Item | Verification Method | Acceptance Completed |
| --- | --- | --- |
| Acceptance of login-ban effect | Test login returns an upgrade prompt |  |


### Open-API interception acceptance
| Task Item | POC | Reviewer | Acceptance Method | Acceptance Completed |
| --- | --- | --- | --- | --- |
| OpenAPI write-ban interception | Owner M | Reviewer C | Call the API to verify interception |  |


## Tenant disconnection
Complete tenant-related service disconnection operations.

| Task Item | POC | Reviewer | Acceptance Result |
| --- | --- | --- | --- |
| Handle expired invitation codes | Owner N | Reviewer D |  |
| Tenant disconnection | Owner N | Reviewer D |  |


## Flush incremental database data (start at specified time)
### Topic backlog inspection
| Category | POC | Inspection Complete with No Backlog |
| --- | --- | --- |
| Binlog Topic | Owner O | Yes |
| Aggregate Topic | Owner P | Yes |


### Data processing
| Database | Operator | Task Started | Task Completed |
| --- | --- | --- | --- |
| Corresponding database | Owner O |  |  |


# Data-center business interception (specified time window)

## Trigger interception (estimated duration)
### Project-team interception operation
| Task Item | Operator | Reviewer | Configuration URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Advance tenant status to "cutover in progress" | Operator A | Reviewer A | Corresponding configuration platform | Yes | Yes |


### Business interception operation
| Task Item | Operator | Reviewer | Acceptance Method | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Execute custom interception script | Owner Q | Reviewer E | Verify function + API interception | Yes | Yes |


## Acceptance across all business lines (estimated duration)
Each business line completes verification of the interception effect.


# Database catch-up and readiness gate (specified time window)
Complete catch-up for incremental synchronization of each database.

| Database Type | Operator | Status |
| --- | --- | --- |
| Business Database 1 | Owner R | Write completed |
| Business Database 2 | Owner R | Write completed |


# Tenant GEO switch & login restoration (specified time window)

## GEO switch and verification for test tenants (specified time window)
### Execute switch and acceptance
| Task Item | Operator | Reviewer | Operation URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Trigger GEO switch API | Operator A | Reviewer F | Corresponding operations platform |  |  |


### Cross-unit metadata refresh
| Task Item | Operator | Reviewer | Task URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Update entity unit information | Owner S | Reviewer G | Corresponding task URL |  |  |


### Business cache cleanup
| Task Item | Operator | Reviewer | Acceptance Method | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Restart instances to clear cache | Owner T | Reviewer H | Verify through service restart |  |  |


### Test tenant status change
Set the test tenant status to "cutover completed".

| Task Item | Operator | Reviewer | Configuration URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Set status to cutover completed | Operator A | Reviewer A | Corresponding configuration platform |  |  |


### Functional / traffic acceptance
Complete functional and traffic verification for test tenants.


## GEO switch and verification for formal tenants (specified time window)
### Execute switch and acceptance
| Task Item | Operator | Reviewer | Operation URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Trigger GEO switch for formal tenants | Operator A | Reviewer F | Corresponding operations platform |  |  |


### Cross-unit metadata refresh
| Task Item | Operator | Reviewer | Task URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Update formal entity unit information | Owner S | Reviewer G | Corresponding task URL |  |  |


### Business cache cleanup
| Task Item | Operator | Reviewer | Acceptance Method | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Restart instances to clear cache | Owner T | Reviewer H | Verify through service restart |  |  |


### Formal tenant status change
Set the formal tenant status to "cutover completed".

| Task Item | Operator | Reviewer | Configuration URL | Operation Completed | Acceptance Completed |
| --- | --- | --- | --- | --- | --- |
| Set status to cutover completed | Operator A | Reviewer A | Corresponding configuration platform |  |  |


### Functional / traffic acceptance
Complete functional and traffic verification for formal tenants.


# Post-switch actions

| Business Line | Action | POC | Expected Execution Time | Execution Completed | Result |
| --- | --- | --- | --- | --- | --- |
| Disable monitoring metrics | Turn off designated metric switches | Owner U | Specified time |  |  |
| Restart async tasks | Bring async tasks back up | Owner V | Specified time |  |  |
| Copy rollback | Restore forced-logout copy | Owner W | Specified time |  |  |
| Pause synchronization link | Pause data synchronization link | Owner X | Specified time |  |  |
| Resource cleanup | Clean redundant resources | Owner Y | Specified time |  |  |
| Cancel fallback-to-origin configuration | Cancel forced fallback-to-origin configuration | Owner G | Specified time |  |  |


The document above is a generalized cutover SOP. It preserves the core process logic while removing all sensitive information. For actual execution, detailed project configuration and validation standards must still be applied.
