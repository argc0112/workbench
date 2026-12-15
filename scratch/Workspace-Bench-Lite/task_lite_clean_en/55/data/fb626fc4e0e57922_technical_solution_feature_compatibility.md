# [Technical Solution] Feature-Top Compatibility Solution

```
Project Owner: XXX
Reviewer: XXX
Juror: XXX
```
Document change history
Record plan changes

# DesignCheckTable

```
This table is updated by the Owner and reviewed by the reviewers
```

| Type of requirement | Technical requirement |
| --- | --- |
| Suite version | |
| Required address | |
| Influence end | PC/Android/iOS/iPad/Web |
| Date of first instance | |
| First-instance status | Passed (no need for second-instance) / Failed (needs to re-examine) / Partially passed (pending second-instance) |
| Date of second review | |
| Second review status | Passed / failed (requires second review) |
| Final review supplement (time, status) | On XX, XX, final review passed / not involved |
| Online date | |
| Online plan | If yes, please post the address (required for more than 1 person per week) |


# 1. Background and goals

## background
Derived from product requirements, it solves the problem of two functions being placed on top at the same time when a new user logs in for the first time, causing user confusion. Specific scenario:  
When a new user logs in for the first time:  
- If the user meets the requirements of function A switch + intra-end entrance switch + minimum version of the client, it will try to remove function B from the top and put function A at the top;  
- If the user meets the main switch of function B and is within the available range, function B will be initialized and delayed and then put on top of its dialogue;  
As a result, two similar functions appeared in the user's top area, causing difficulty in understanding and potential negative feedback.  

## Target
### Business goals  
When users have permission to use function A and function B at the same time, avoid placing both on top at the same time to reduce negative feedback from users.  

### Technical goals  
Accurate judgment of conditions ensures that only one of function A and function B can be pinned to the top; it does not affect the stability of the original function link.  


# 2. Detailed plan

## 2.1 Solution selection and detailed design

### Summary of current situation  
Current function B pinned link: When it is not initialized, the client polls and tries to initialize. If the conditions are met, a dialogue is created and delayed pinned.  

### Function B initialization solution  
#### Option 1: Initialize function B but not pin it to the top (selected)  
If the current environment meets the conditions for feature A to be on top, function B will not be on top.  
Judgment conditions:  
1. The client version meets the minimum requirements of the corresponding platform;  
2. The user is in function A switch;  
3. The tenant and user are in the function B main switch, or the user is in the main switch + exemption list, or the tenant source meets specific conditions;  
4. The user is not in the function A blacklist;  
Advantages: Users retain the function B main dialogue and are compatible with old scenarios;  
Disadvantages: Function B dialogue may still appear at the top of the feed;  

#### Option 2: Do not initialize function B  
If the top condition of function A is met, the main dialogue of function B will not be created;  
Advantages: Only function A is displayed on the user side, which is conducive to new product promotion;  
Disadvantages: User experience within the same tenant is inconsistent and the potential impact is large;  

**Reason for choosing Option 1**: Option 2 may cause the session entrance of Function B to be visible but unusable. The impact is unknown and multiple points need to be verified;  
**Plan B**: Add a delay of 30 seconds to 1 minute (configurable) to the top function of function A. Let function B be on top to be executed first. After function A is on top, function B will be deleted to ensure that function B is not on top at the same time.  

### Special scene solutions  
Problem: The user already has function A pinned to the top. After joining the lab, the old function will be pinned to the top, resulting in two pins;  
Solution:  
Short-term: When function B is pinned to the top, determine whether function A is pinned;  
Mid- to long-term: Function B will no longer be on top;  
Bad case: The user manually cancels the top function A and then joins the laboratory, which may cause the top function B to disappear;  

## 2.2 Interface definition  
### "RPC" function visibility judgment interface  

```
struct VisibilityCheckRequest{
    1: required i64 UserID, // User ID
    2: optional i64 TenantID, // Tenant ID
    255: optional base.Base Base,
}

struct VisibilityCheckResponse{
    1: optional bool IsVisible, // Whether function A can be pinned to the top
    2: optional bool IsPinned, // Whether feature A is currently pinned
    255: optional base.BaseResp BaseResp,
}
```

## 2.3 Storage and cache design  
Not involved  

## 2.4 MG Design  
The interface is routed according to users, and since the switch is unified across multiple regions, no impact is expected.  

## 2.5 Exception handling  
When calling the visibility judgment interface fails, function B is not pinned.  

## 2.6 Sensitive data processing  
Not involved  

## 2.7 Security design  
### Business authentication  
| Verification category | Specific inspection items | Whether involved |
| --- | --- | --- |
| Business authentication | New interface | Yes |
| | There have been interface logic changes | No |
| | Logic changes in non-interface scenarios | No |

### Security items such as encryption  
| Verification category | Specific inspection items | Whether involved |
| --- | --- | --- |
| Sensitive field storage | Persistent storage of sensitive fields | No |
| Storage key | Code repository storage key | No |
| Generic Risk | XSS Risk | No |
| | CSRF risk | No |
| | Utilization of black ash production | No |
| | Compliance Audit | No |
| | Introduce third-party packages | No |

## 2.8 Monitoring items  
| Monitoring content | Monitoring address |
| --- | --- |
| | |

## 2.9 Private interoperability design  
Not involved  

## 2.10 Capacity Planning  
Not involved  

## 2.11 Added call chain traffic assessment  
| Service | Interface | Estimated traffic | Current limiting configuration | Usage scenarios |
| --- | --- | --- | --- | --- |
| Service X | Visibility judgment interface | <5QPS | | |

## 2.12 Risk Control  
New function switch: Determine whether function B is enabled when it is on top to avoid the impact of service rollback.  

## 2.13 Upstream incompatible changes  
Not involved  

## 2.14 Performance Impact Assessment  
See MG design chapter.  


# 3. Automated test case design  
## 3.1 Business core process case coverage  
Covers the top-level logic of Function A/Function B in tenant, role, and permission scenarios.  

## 3.2 Exception case coverage  
Covers different client versions, switch states, and private deployment scenarios.  


# 4. Scheme CheckList  
| Inspection module | Inspection items | Conclusion | Detailed information |
| --- | --- | --- | --- |
| Authentication security | Are there interface security measures | | |
| | Whether the interface authentication is complete | | |
| Storage module | Whether sensitive information is stored | | |
| Service performance | Whether to complete the performance evaluation | | |
| | Whether to complete the core dependency sorting | | |


# 5. Workload Assessment and Milestones  
(slightly)  

# 6. Testing precautions  
QA resources are required to cover different versions of Function A/Function B top-level scenarios.  

# 7. Online plan  
Service X: Fully loaded  
Service Y: Grayscale Medium  
Service Z: Not online  

# 8. Review records and conclusions  
(slightly)  

#9. Do you need to initiate a CR meeting?  
(Based on demand risk assessment)  
---
The above is the modified document, ensuring that all sensitive information and specific details are hidden, while retaining the core logic of the original solution.
```