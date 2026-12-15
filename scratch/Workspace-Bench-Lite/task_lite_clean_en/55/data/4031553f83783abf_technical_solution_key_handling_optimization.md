# [Technical Solution] Optimization of disbanded encrypted single chat session mapping processing

```
Project Owner: XXX
Reviewer: XXX
Juror: XXX
```
Document change history
An example is as follows: Record plan changes

| Change event | Modified content | Modified by | Time |
| --- | --- | --- | --- |
| Create | Create Document | XXX | XXX |


# DesignCheckTable

```
This table is updated by the Owner and reviewed by the reviewers
```

| Requirement Type | Technical Optimization |
| --- | --- |
| Suite version | |
| Internal address | |
| Impact Terminal | PC/Mobile Terminal/Web Terminal |
| Date of first instance | |
| First-instance status | Passed (no need for second-instance) / Failed (needs to re-examine) / Partially passed (pending second-instance) |
| Date of second review | |
| Second review status | Passed / failed (requires second review) |
| Final review supplement (time, status) | On XX, XX, final review passed / not involved |
| Online date | |
| Online plan | If yes, please post the address (required for more than 1 person per week) |


# 1. Background and goals

## background
Introduce the background of the project, specifically what problems are solved or what functions are achieved, including business background and technical background  
Derived from product requirements, product requirements documents need to be attached  
The goal of this section is that even non-experts can quickly understand the context through this module  

When creating an encrypted single chat, the mapping between the single chat user and the single chat ID will be written in the **distributed storage system** through the **Create session mapping interface** (written and diffused according to the unit where the participating user ID is located) (key: session mapping key containing user ID and encryption mode, value: session ID)  
Encrypted single chats can be actively dismissed by the user (specified instructions) or passively dismissed (scheduled tasks scan expired sessions). After the dismissal, the relevant table data in the **relational database** will be physically deleted, and the session mapping in the distributed storage will also be deleted through the **Delete Session Mapping Interface** (diffused according to the unit where the user ID is located)  

In a cross-unit migration scenario, users may search for dismissed encrypted single chats:  
User A creates sessions in unit X and user B creates sessions in unit Y, and the mapping is written to unit X+Y; user B migrates to unit X; the scheduled task is executed in unit  

## Target
### Business goals
Users will not be able to search for disbanded encrypted single chats  

### Technical goals
Does not affect the stability of existing links online  


# 2. Detailed plan

## 2.1 Solution selection and detailed design (architecture, flow chart, etc.)
The description should be as concise as possible and can clearly describe the advantages, disadvantages and general direction of each solution.  
Reconstruction projects must consider traffic Diff, and the solution design must describe the coverage and design method of traffic Diff.  

### Incremental session mapping processing:
After disbanding the encrypted single chat, the current deletion mapping is routed to the unit where the participating user is located through the deletion interface, and is modified to be routed to all units to delete the mapping.  

### Existing session mapping processing

#### Alternative 1
Use **data synchronization tool** to scan all encrypted single chat mappings based on key patterns from distributed storage/cache, develop an HTTP interface to clean the inventory: read the session ID, call RPC to query whether the session exists, and delete the mapping if it does not exist.  
Advantages: Good user experience, no more dismissed sessions found  
Disadvantages: higher cost, temporary problems with data synchronization tools  

#### Alternative 2
Add asynchronous logic to the session query interface: call RPC to check the validity of the queried session, and delete the mapping if it is invalid.  
Advantages: simple logic, no need to scan in full  
Disadvantages: Users may temporarily search for dissolved sessions, which will be automatically restored later.  

#### Alternative 3 (tentative)
Query all valid encrypted single chats from the relational database. After calling RPC to confirm the existence, flash the distributed storage of each unit as **valid session mark** (key: session ID tag key, value: valid identifier); if there is a session mapping during query, check the valid mark again. If there is no mark, it will be regarded as dissolved and will not be returned.  
Advantages: Good user experience, no more dismissed sessions found  
Disadvantages: The inventory valid session mark needs to be refreshed; the query interface adds synchronous storage query, and the delay increases slightly; the inventory mark needs to be synchronized when adding a new unit  

After the above steps are completed, the group needs to discuss whether there are any problems with the general direction.  
Give a conclusion on the solution choice and briefly describe the reasons  

## 2.2 Interface definition (important)

### Operation HTTP interface definition:

| path | function description | request parameters | request parameter description | response |
| --- | --- | --- | --- | --- |
| /service/operation/scan | Scan the encrypted single chat ID and print the log | start_cursor | Read the starting position of the user list to be processed | Return the log ID, you can check the progress through the log ID |
| | | is_assign_shards | Default false, whether to scan only the specified database shards | |
| | | shard_ids | Specify the shard list (multiple commas separated), effective when is_assign_shards=true | |
| /service/operation/flush | Write to distributed storage based on the session ID list | start_index | The starting line number of the scanned file (default 0) | Return the log ID, you can view the progress through the log ID |
| | | end_index | The end line number of the scanned file (default maximum value) | |
| | | is_assign_ids | Default false, whether to process only the specified session ID | |
| | | chat_ids | Specify a list of session IDs (multiple commas separated), effective when is_assign_ids=true | |

## 2.3 Storage and cache design (required)
It does not involve adding new storage types, only adjusting the read and write logic of existing storage.  

## 2.4 Cross-unit design (required)
Not involved  

## 2.5 Exception handling (required)
Deleting session mapping is a weak dependency, and failure is ignored; compensation deletion can be triggered through the session query interface.  

## 2.6 Sensitive data and how to handle sensitive data (required)
Not involved  

## 2.7 Security design (required)

### Business authentication
| Verification category | Specific inspection items | Whether involved |
| --- | --- | --- |
| Business authentication | Is there a new interface | Yes |
| | Is there any interface logic change? | Yes |
| | Non-interface scenarios, whether to write logic changes | No |

### Security items such as encryption
| Verification category | Specific inspection items | Whether involved | Fill in the conclusion |
| --- | --- | --- | --- |
| Sensitive fields | Persistent storage L4 fields | No | - |
| Store key | Store key in code repository | No | - |
| Generic Risk | XSS Risk | No | - |
| | CSRF risk | No | - |
| | Utilization of black ash production | No | - |
| | Compliance Audit | No | - |
| | Introduce third-party external packages | No | - |

### Security discussion and conclusion record
| Discussion Scenario | Safety Conclusion | Remarks |
| --- | --- | --- |
| - | - | - |

## 2.8 Monitoring items (required)
- New session validity check RPC call volume  
- Clean up the number of invalid session mappings  

## 2.9 Private interoperability design (required)
This requirement does not support private interoperability  

## 2.10 Capacity Planning
Not involved  

## 2.11 Added call chain traffic assessment (required)
The peak XXQPS of the session query interface in 24 hours, and the number of new validity check calls accounts for about 1%  

## 2.12 Risk Control (required)
The session mapping cleanup logic can be gradually increased or turned off through the configuration center.  

## 2.13 Are there any incompatible changes to the upstream business (required)
No  

## 2.14 Performance Impact Assessment (required)
Asynchronous links do not involve increased time consuming on core links  


# 3. Automated test case design
Single test is the most basic requirement, and iterative requirements need to update single test & automated test simultaneously.  

## 3.1 Business core process case coverage
- Create encrypted single chat normally → Dismiss → No results found in search  
-Create→Disband→Search without results in cross-unit migration scenario  

## 3.2 Exception case coverage
- Compatibility when configuration switch is off  
- Cross-unit data inconsistency scenarios  


# 4. Scheme CheckList 

| Examination module | Examination items | Conclusion (yes/no/not dependent) | Detailed information | Others |
| --- | --- | --- | --- | --- |
| Authentication and security module | Are there interface security protection measures | To be filled in | - | - |
| | Whether the interface authentication is complete | To be filled in | - | - |
| Storage module | Is any sensitive information stored | No | - | - |
| Service performance | Whether to complete the performance evaluation | To be filled in | - | - |
| Service monitoring | Whether to sort out core management | To be filled in | - | - |


# 5. Workload Assessment and Milestones
To be filled in  

# 6. Testing precautions
- Reserve QA resources in advance  
- Thorough self-assessment  

# 7. Online plan (required)
To be filled in  

# 8. Review records and conclusions
To be filled in  

# 9. Whether it is necessary to initiate a CR meeting
To be evaluated  
```