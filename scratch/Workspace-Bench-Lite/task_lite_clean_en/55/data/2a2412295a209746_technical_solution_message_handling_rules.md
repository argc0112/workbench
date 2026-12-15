# [Technical Solution] Optimize the automatic reply function: keep the badge & quote reply without marking it as read after the user sends a message
Create a copy: Do not modify this template, use [Use this template] in the upper right corner to automatically create a copy

```
Project Owner: [Project Leader]
Chief Reviewer: [Chief Reviewer]
Juror: [Relevant Team]
```
Document change history
An example is as follows: Record plan changes

| Change event | Modified content | Modified by | Time |
| --- | --- | --- | --- |
| Create | Create Document | [Document Creator] | [Created Date] |


# DesignCheckTable

| Requirement Type | Technical Optimization |
| --- | --- |
| Suite version | |
| Related addresses | |
| Influence end | PC/Android/iOS/iPad/Web |
| Date of first instance | |
| First-instance status | Passed (no need for second-instance) / Failed (needs to re-examine) / Partially passed (pending second-instance) |
| Date of second review | |
| Second review status | Passed / failed (requires second review) |
| Final review supplement (time, status) | [Date], final review passed / not involved |
| Online date | |
| Online plan | If yes, please post the address (required for more than 1 person per week) |


# 1. Background and goals

## background
Auto-reply is currently an important means of acquiring customers for a certain functional module. The current problem is: when a user creates an auto-reply function and other users trigger the auto-reply, the badge from the creator's perspective will be eliminated. The previous method of automatically marking unread was a poor experience.

## Target
### Business goals
Improve the overall experience of automatic reply and strengthen the effect of customer acquisition function; ensure that in various trigger scenarios, the creator's badge can be retained and will not be affected by the identity of the triggering user.

### Technical goals
Performance quality: The current function uses the reply message interface of the open interface to implement automatic reply, which is processed through context transfer. It only involves the link of the functional scenario and does not affect other services. The requirement is to reduce operations related to sending messages, and the read log processing is in an asynchronous format, which is not expected to affect the performance of the creation interface.  
Stability: The new function is controlled by configuring the whitelist and the application identification passed by the context. If there is an abnormality online, deleting the corresponding whitelist can quickly stop the loss.


# 2. Detailed plan
Please delete the parts that are not involved (including this bank)

## 2.0 Key terms
badge: refers to the number of new unread messages in the session that are considered badges, taking into account issues such as message visibility.  
read log: refers to the reading time when the message has been read.

## 2.1 Solution selection and detailed design (architecture, flow chart, etc.)
The current processing logic of the automatic reply function: When the client views the automatic reply message, there is a scenario where the read status does not match the badge. The root cause is that the open interface used by the automatic reply calls the message service creation interface at the bottom, and the interface asynchronously modifies the read log and read position. The client will update the read position and badge count for messages sent by itself, but messages sent through the open interface will cause badge exceptions.

## Overall requirements deduction process
When the upstream of the automatic reply function calls the open interface, the application ID is transparently transmitted through the context; a new configuration whitelist records the application ID that requires special processing; in the creation interface, if the context resolves to the application ID and hits the whitelist, the read position and log will not be modified; when the message is pushed to the client, the client determines whether to handle the badge specially based on the specialized field.

## Alternative 1: Put the specialized fields into the Push structure (recommended)
Add the IsClearBadge field in the Push request structure to identify whether to clear the badge. Advantages: The modification has a small impact and the amount of changes is small.

## Alternative 2: Put specialized fields into message entities
Add the IsAutoReplyMessage field in the message entity to identify whether it is an automatic reply message. Advantages: It can be used as a general scenario to support other business access.

## 2.2 Interface definition (important)
Already in 2.1

## 2.3 MG Design (Important)
No, this modification does not involve the MG design of creating interfaces, and the original logic is maintained.

## 2.4 Exception handling
No

## 2.5 Sensitive data and how to handle sensitive data
No, this requirement does not involve sensitive data.

## 2.6 Security design (required)
Permissions related: This modification does not involve permission changes; data security: only non-sensitive application identifiers are transparently transmitted, without encrypted storage; front-end security: not involved.

## 2.7 Monitoring items (required)
No

## 2.8 Private interoperability design
No

## 2.9 Capacity Planning
No

## 2.10 Risk Control
No

## 2.11 Detailed process of infrastructure operation
No


# 3. Automated test case design
Single test is the most basic requirement. Iterative requirements need to update the single test & automated test simultaneously. You cannot go online without passing the test.

## 3.1 Business core process case coverage
Cover normal processes (query/create/update, etc.) and consider tenant, role, and permission scenarios.

## 3.2 Exception case coverage
Consider scenarios such as privatized deployment, configuration switches, and environmental data consistency.


# 4. Scheme CheckList 

| Examination module | Examination items | Conclusion (yes/no/not dependent) | Detailed information | Others |
| --- | --- | --- | --- | --- |
| Authentication, security module | Whether there are interface security protection measures | Not dependent | | |
| | Whether the interface authentication is complete | Not dependent | | |
| | Whether a security risk control assessment has been conducted | No reliance | | |
| | Do you need a security risk control solution | Not dependent | | |
| | Is there a fund security plan | No reliance | | |
| | Whether there are sensitive data fields and whether display desensitization is involved | No | | |
| | Are there sensitive data fields that need to be encrypted for transmission | No | | |
| Storage module | Is there any sensitive information stored | No | | |
| | Whether sensitive information is stored encrypted | No | | |
| | Database master-slave delay, whether it has any impact on business | No | | |
| | Whether database usage and QPS estimates are used | No | | Required when service changes and system optimization are involved |
| | Whether caching is used? Estimation of usage and QPS | No | | Required when service changes and system optimization are involved |
| | Whether the cache is compressed and whether the expiration policy is reasonable | No | | Required when service changes and system optimization are involved |
| | Will database changes affect the downstream dependent data | No | | For details, see: Issues with database changes on downstream data dependent business parties |
| | Do you need to clean the data | No | | |
| | Time fields are stored in UTC | No | | |
| Service performance | Whether to complete the performance evaluation | Yes | | |
| | Whether the core relying party sorting has been completed | Yes | | |
| | Whether to complete the estimation of core dependency QPS | Yes | | |
| | Do you need to re-evaluate the capacity | Yes | | Required when service changes and system optimization are involved |
| Data warehouse/data platform module | Whether to rely on data center | No | | |
| | Whether to rely on data warehouse | No | | |
| Service monitoring | Whether the core business management has been sorted out | No | | |
| | Whether the monitoring alarm is complete | No | | |
| | Whether to add new buried points | No | | |
| Configuration synchronization | Are there differences in configurations in different environments | No | | |
| Others | Whether the interface relies on idempotence | No | | |
| | Whether both parties have a consistent understanding of the interface document | Yes | | |
| | If connected to the relevant system, whether to complete the authorization | Not dependent | | |


# 5. Workload Assessment and Milestones
To achieve the goal of milestone disassembly, estimate the working hours and time points; requirements for development exceeding one week need to be reviewed in batches; self-test results need to be added.


# 6. Testing precautions
Whether to reserve test resources; whether to deploy a separate test environment; how to create test data; whether key services are involved.


# 7. Online plan
For complex requirements, it is necessary to confirm the online plan, and consider grayscale large-scale, smooth upgrade, and rollback plans.


# 8. Review records and conclusions

## First instance record
### in conclusion
### TODOlist

## Second trial record
If there are major changes to the plan (>1 person-day), the design needs to be modified and re-evaluated.
```