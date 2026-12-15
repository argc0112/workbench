# [Technical Solution] Optimization of preview update process

```
Project Owner: [Placeholder]
Chief Judge: [Position]
Juror: [Position]
```
Document change history
An example is as follows: Record plan changes

| Change event | Modified content | Modified by | Time |
| --- | --- | --- | --- |
| Create | Create Document | [Placeholder] | [Placeholder Date] |
|  |  |  |  |


# DesignCheckTable

```
This table is updated by the Owner and reviewed by the reviewers
```

| Requirement Type | Technical Optimization |
| --- | --- |
| Package version | [Placeholder] |
| Business address | [Placeholder] |
| Influence end | PC/Android/iOS/iPad/Web |
| Date of First Instance | [Place Placement] |
| First-instance status | Passed (no need for second-instance) / Failed (needs to re-examine) / Partially passed (pending second-instance) |
| Date of second review | [Placeholder] |
| Second review status | Passed / failed (requires second review) |
| Final review supplement (time, status) | [Placement] month [Placement] day, final review passed / not involved |
| Online date | [Placeholder] |
| Online plan | If yes, please post the address (required for more than 1 person per week) |


# 1. Background and goals

## background
[Special Project] Preview process optimization  
The UpdatePreview interface is provided for the preview business to actively update preview cards. Each update will bring about preview pull request amplification.  
Taking the preview in the message as an example, each preview update will cause the number of PreviewToken * the number of groups * the number of pull preview requests per user  
Problems currently faced: When previewing business updates, the frequency of updates is uncontrolled, easily causing hot spots, developers have different implementation methods, and there are no standards and constraints on best practices.  
Previewing a large number of updates will crowd the Push channel and may cause delays in pushing other messages.  
The amplification of pull traffic triggered by a large number of updates has an impact on developer services.  
Current strategy:  
The update current limit for a single PreviewToken is 1 QPS and the total amount of push is limited, which is a relatively rough approach and has an impact on the overall usability of preview (in the history, there have been inconsistencies between document preview, business preview and actual information)  
Some scenarios have a lazy loading strategy (in the message scenario, lazy loading will be enabled for groups with more than 200 people, but it is not effective for single links to spread updates in a large number of small groups)  
Hotspot reporting, support hotspot killing (relatively lagging, a cover-up method)  
Existing preview update process:  
The relationship between host resources, PreviewToken and business URL, using messages as an example  
Host resource + URL and PreviewToken one-to-one  
PreviewToken and business URL (resource) many-to-one

## Target
What goals do you want to achieve and how to measure it? It is best to have quantitative indicators.  
Stability: The sales peak of update requests has been merged, the push peak traffic has been reduced by 50%, and the preview pull traffic has dropped by 20% month-on-month.  
Availability: Requesting a merge ensures that preview business updates will be reached, ensuring final consistency;  
Performance quality: For discrete type requests, it can be reached immediately, ensuring that there is no obvious increase in user experience.

# 2. Detailed plan
Please delete the parts that are not involved (including this bank)

## 2.0 Key terms

| Terminology | Explanation |
| --- | --- |
| Host | The relying party for URL preview card rendering. For example, if the card is rendered in a message, the host refers to the communication tool. If the card is rendered in the document, the host refers to the document tool |
| Business party/preview developer | The provider of URL preview data is usually the owner or maintainer of the relevant URL domain name. For example, the corresponding business party provides link preview data for business domain names, and the corresponding business party provides link preview data for business systems |
| PreviewToken | One-to-one correspondence between preview primary key UUID and host resource ID+URL |


## 2.1 Solution selection and detailed design (architecture, flow chart, etc.)
The description should be as concise as possible, and it is enough to clearly describe the advantages and disadvantages of each plan and its general direction.  
Reconstruction projects must consider traffic Diff. The solution design must describe the coverage and design method of traffic Diff. Traffic Diff must be performed on L0 links and security links.  
For preview business, the core of update request merging is to combine redundant requests into one and reduce update frequency.  
This is different from push merging in other businesses (other businesses mostly aggregate data pushed multiple times together and push it once)  
The core difference of the plan  
The main difference between Option 1 and Option 2 is consumer-side aggregation or production-side aggregation. Option 2 aggregation logic implementation is simpler and easier to expand, but it introduces an extra dependency on redis.  
Solution three is an expansion and supplement of solution two. It mainly solves the problem of immediacy of low-frequency requests and ensures that low-frequency update requests can be executed immediately.

## Alternative 1
Idea: Unified interception of update traffic and asynchronous consumption. Ensure orderliness by hashing the message queue + Partition key to the same Queue, and then push it to the downstream after aggregation and processing during consumption.  
All requests are written to the message queue for asynchronous processing, based on PreviewToken Hash (PreviewToken contains business and scenario information)  
When consuming, aggregate requests for a certain time window or a certain batchSize, and aggregate consumption and batch submission of consumption data by manually submitting commit offsets.  
Advantages: The solution is relatively simple, basically relying on message queue capabilities. The production end uniformly intercepts update traffic, and the consumer end performs batch consumption through unified flow control configuration.  
shortcoming:  
Discrete traffic will also have time window delays  
It needs to go through at least the end-to-end delay of one message queue (about 100ms, which has a good impact on the preview)  
All services have a unified aggregation window time, and it is difficult to extend support for different preview services using different aggregation windows.

## Alternative 2
Idea: The same solution: unified interception of update traffic and asynchronous consumption. The difference is aggregation during production. Since production is distributed, middleware needs to be introduced for centralized processing.  
After receiving the update request, write Redis lock through SETNX based on PreviewToken to achieve generation-side aggregation.  
If the SETNX write is successful, the update event (update request body) will be written to the message queue delay queue. If the write fails, the request will be discarded.  
Delay queue consumes normally and pushes to downstream  
advantage:  
Redundant requests are discarded directly, occupying less resources.  
The consumer does not need to manually submit the commit offset, further reducing complexity.  
Generation-side aggregation is relatively easy to expand and can configure different aggregation windows based on different services.  
shortcoming:  
Discrete traffic will also have time window delays  
It needs to go through at least the end-to-end delay of one message queue (about 100ms, which has a good impact on the preview)  
Compared with plan 1, a redis dependency is introduced

## Alternative 3 [Selected]
Idea: Based on the second solution, for a request in a time window, the first request is executed synchronously to ensure immediacy, and multiple requests are executed asynchronously to reduce the frequency by aggregating them.  
After receiving the update request, write Redis lock through SETNX based on PreviewToken to achieve generation-side aggregation.  
If SETNX is written successfully: 1. Write the update event to the message queue delay queue 2. Synchronously execute Push preview update  
If SETNX writing fails: Overwrite the update request body into Redis based on PreviewToken  
When delaying queue consumption events, check whether there is an existing preview update request body in Redis based on PreviewToken. If it exists, it will be pushed to the downstream for normal consumption.  
advantage:  
Discrete flows are executed synchronously without time window delays  
Generation-side aggregation is relatively easy to expand and can configure different aggregation windows based on different services.  
shortcoming:  
It needs to go through at least the end-to-end delay of one message queue (about 100ms, which has a good impact on the preview)  
The implementation complexity is slightly higher than that of option 2  
Compared with plan 1, a redis dependency is introduced

### Process Design
After the above steps are completed, the group needs to discuss whether there are any problems with the general direction.  
Give a conclusion on the solution choice and briefly describe the reasons

## 2.2 Interface definition (important)
Not involved

## 2.3 Storage and cache design (required)
The key is previewToken and the specified UserIDList MD5 value  
Added Redis:  
KEY: xxx_PreviewToken Value: 1 Expiration time: request aggregation window time  
KEY: xxx_PreviewToken Value: UpdateRequest Clean up after reading, the default expiration time is one minute

## 2.4 MG Design (required)
No changes involved

## 2.5 Exception handling (required)
Dependent components are not available  
Redis is unavailable, aggregation operations are not performed, and flow control is strictly limited.

## 2.6 Sensitive data and how to handle sensitive data (required)
Not involved

## 2.7 Security design (required)
Instructions for filling in:  
Business authentication, determine whether it is involved, skip directly if "No"; if "Yes", please fill in detailed information in the form;  
Determine whether encryption and other security items are involved, skip it if "No"; if "Yes", fill in according to the form instructions;  
Documentation of safety discussions and conclusions is sufficient with text descriptions.

### Business authentication
Determine whether to fill in the authentication point form

| Verification category | Specific inspection items | Whether involved |
| --- | --- | --- |
| Business authentication | Is there a new interface | No |
| Is there any interface logic change | Yes | |
| In non-interface scenarios, whether to write logic changes, such as scripts, MQ, etc. | No | |

Instructions for filling out the authentication point form  
For specific rules, please refer to: [Authentication Instructions Document Placeholder]  
Highlighting rules:  
Whether there is cross-tenant risk: "Yes", "No";  
Whether it is an authentication function: "Yes", "No";  
Whether safety products are involved: divided into two categories:  
Backend control: "External communication permissions", "Communication and collaboration", "Organizational structure visible range" and other management backend points;  
Content compliance: "Content Control-DLP (Data Leakage Prevention)", "Content Control-TNS (Sensitive Content)", "SecLink".  
Whether logical authentication is involved: Strong coupling with business. Taking groups as an example, it includes but is not limited to: group relationship authentication and group settings.  
OAPI interface general authentication: application visibility scope, etc.  
Note that if the business scenario is complex and there are many front-end links, it is recommended to supplement the text description.  
If interface changes are involved, you need to fill in the "Authentication Points" form below:

| Method name/scenario name | Method category | Interface change type | Service | Action | Object | Whether there is a cross-tenant risk | Whether it is an authentication function | Whether it involves security products | Whether it involves logical authentication | OAPI interface universal authentication | Remarks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Preview update | RPC | Interface changes | Preview service | Update preview | Preview card | No | No | Not involved | Not involved | Not involved | |
|  |  |  |  |  |  |  |  |  |  |  |  |


### Security items such as encryption
[Security design standard document placeholder]

| Verification category | Specific inspection items | Whether involved | Fill in the conclusion |
| --- | --- | --- | --- |
| Sensitive fields store user UGC or PII sensitive fields. | Persistent storage of L4 fields to RDS, Abase, Redis, etc.; short-term caching does not require encryption. | No | Clear storage, storage fields and encryption methods, such as Storage: RDS: [table name placeholder] Storage field: [field placeholder] Encryption method: unified encryption and decryption |
| Storage keys, etc. are prohibited from being stored in the code warehouse. It is recommended to encrypt storage in the configuration center. | No | | |
| General risks Consider when adding new front-end pages and http interfaces. |
| CSRF risk (impact of new http interface) | No | | |
| Black and gray product utilization | Black product attacks, image bed problems, etc. | No | Text description is enough, such as: [Interface placeholder], access frequency control strategy, call [number of times placeholder] times a day |
| Compliance audit | Determine whether there is a compliance audit for sensitive operations, such as modifying user data, etc. | No | Just a text description, such as: The first introduction of a third-party package "[package name placeholder]", no compliance risk |
| Whether third-party external packages have been introduced | No | | |


### Security discussion and conclusion record

| Discussion Scenario | Safety Conclusion | Remarks |
| --- | --- | --- |
|  |  |  |


## 2.8 Monitoring items (required)
Metric management and monitoring the market  
New P0&P1 services need to be added to the stability disk  
The specific content needs to be modified in conjunction with the technical solution to provide effective monitoring. The default injection monitoring does not need to be listed here. Effective monitoring needs to reflect whether the online effect is in line with expectations, and can expose abnormal problems, for example: access to the current limiting component requires monitoring of released and restricted traffic; increasing authentication logic needs to monitor the QPS of authentication pass, rejection and failure.

| Monitoring content | Monitoring address |
| --- | --- |
| Preview update Push traffic | [Monitoring address placeholder] |
| Preview pull traffic | [Monitoring address placeholder] |


## 2.9 Private interoperability design (required)
Not involved

## 2.10 Capacity Planning
It is estimated that MySQL will add more than 10 million rows/day, Abase and TOS will exceed 100G/day, Redis persistent data will exceed 100M/day, and the daily average new QPS of the gateway will exceed 500/s, so you need to be invited to join the evaluation.  
When new requirements change, try not to use the [Library Name Placeholder] library anymore, and give priority to choosing other libraries based on business scenarios;  
Estimated daily increment of MySQL, Abase, Redis, and TOS storage due to demand changes  
Estimated daily increase in gateway QPS (PB interface QPS) due to demand changes  
Database selection for new data tables and estimation of database incremental pressure  
Redis distributed lock, request body storage of UpdataPreviewByToken  
Storage 5.5+3.28 =8.78M  
Distributed lock: Number of PreviewTokens actively updated in a single day = generated in a single day + previously generated (calculated based on 80% active retention) * 5 days = 4.3W+3.44W +2.75W+2.2W+1.76W =14.45W. Assuming that these Tokens continue to be active within a day, storage = 14.45W *40(B)=5.5M  
The request body of updataPreviewByToken:8.6W*(40B)/1024/1024=3.28M  
Update Token 4.3W*2 within two days  
Ops <7.5K  
Distributed lock: SetNX extreme case assumes that the peak pull preview request in a day is <6K. Consider local lock filtering. The average should be around 2K.  
Request body of updataPreviewByToken: Set & Get 5*300 =<1.5K  
Assume that the average number of Tokens that meet the preview update conditions is 5  
Assume that all current businesses have been migrated to using URL updates, and the update QPS peak value is 300.

## 2.11 Added call chain traffic assessment (required)
Not involved

## 2.12 Risk Control (required)
[Grayscale process specification document place]  
For requirements involving L0-L3 links and security-related requirements, there must be a switch that can stop losses with one click.  
If yes, add switches and strategies  
Business update traffic limit  
Involving a new process, configure the center switch to stop loss with one click (because it is triggered by the business, this process cannot use the grayscale switch)

## 2.13 Are there any incompatible changes to the upstream business (required)
Is it possible that this requirement will cause incompatible changes to the upstream? If yes, please add relevant description:  
Is there an impact scope assessment? What is the scope of influence?  
Are there any well-known upstream business parties? Does the upstream business need to be transformed? Renovation schedule?  
Are there any means to temporarily stop losses?  
No

## 2.14 Performance Impact Assessment (required)
Will this requirement introduce large performance overhead and affect the time consumption of core links?  
Whether the link involves MG  
(Cross cannot exceed 2 times in the MG scenario, and the expected performance degradation is controlled within 400ms and shall not exceed 800ms)  
How much time is expected to increase when the link does not involve MG (focus on RPC and I/O operations, and whether there are I/O operations within the loop)  
Low frequency updates are not affected  
High-frequency updates are expected to be aggregated in a 10s time window (adjustable)

# 3. Automated test case design
Single test is the most basic requirement. Requirement iteration needs to update single test & automated test simultaneously. There can be no situation where the test goes online without running through.  
After the test case design is completed, you need to paste the test link

## 3.1 Business core process case coverage
normal course of business  
Query -> Create -> Update etc.  
Based on the above logic, consider the following situations and cover them as much as possible  
tenant  
Role  
Permissions

## 3.2 Exception case coverage
Points to consider:  
Whether to deploy privately  
Switch status  
Does the PSM merger involve  
Is there any inconsistency in environment data during the online process? Inconsistency in environment data in multiple regions?

# 4. Scheme CheckList 

| Examination module | Examination items | Conclusion (yes/no/not dependent) | Detailed information | Others |
| --- | --- | --- | --- | --- |
| Authentication and security module | Are there interface security protection measures | | | |
| | Whether the interface authentication is complete | | | |
| | Whether a security risk control assessment has been conducted | | | |
| | Do you need a security risk control plan | | | |
| | Is there a fund security plan | | | |
| | Whether there are sensitive data fields and whether display desensitization is involved | | | |
| | Whether there are sensitive data fields that need to be encrypted for transmission | | | |
| Storage module | Whether sensitive information is stored | | | |
| | Whether sensitive information is encrypted and stored | | | |
| | Database master-slave delay, whether it has any impact on business | | | |
| | Whether database usage and QPS estimates are used | | | Required when service changes and system optimization are involved |
| | Whether caching is used? Usage and QPS estimates | | | Required when service changes and system optimization are involved |
| | Whether the cache is compressed and whether the expiration policy is reasonable | | | Required when service changes and system optimization are involved |
| | Will database changes affect the downstream dependent data? | | For details, see: Issues with database changes on downstream data dependent business parties |
| | Do you need to clean the data | | | |
| | Date, Datetime fields store time in UTC | | | |
| Service performance | Whether the performance evaluation has been completed (QPS/dependencies and other details need to be noted in detail) | | | |
| | Whether to complete the core relying party sorting | | | |
|  |