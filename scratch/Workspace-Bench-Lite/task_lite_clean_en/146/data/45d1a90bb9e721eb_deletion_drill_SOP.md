# System Data Deletion and Recovery Drill SOP

# Drill Issue Log

| Issue Description | Severity | Investigation Result | Business Line | Reporter | Follow-Up Group | Detailed Explanation |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |


# Drill Timeline

# Drill Tenants and Business Entities
The entities used for testing are divided into four groups: A, B, C, and D.
A. Delete-only entity list: perform deletion only, do not restore data, no business acceptance required
B. Full-data restoration entity list after deletion: restore all data after deletion, no business acceptance required
C. Partial-data restoration entity list after deletion: restore part of the data tables after deletion, no business acceptance required
D. Restore-and-verify-routing entity list after deletion: newly created entities, restore and rewrite routing after deletion, business functional acceptance required

| Business Line | Test POC | A. Delete-Only Entity List | B. Full Data Restoration Entity List | C. Partial Data Restoration Entity List | D. Restore and Verify Routing Entity List |
| --- | --- | --- | --- | --- | --- |
| Application Service A |  |  |  |  |  |
| Content Management Service |  |  |  |  |  |
| Foundational Platform Service |  |  |  |  |  |
| Video Collaboration Service |  |  |  |  |  |
| Calendar Service |  |  |  |  |  |
| Mail Service |  |  |  |  |  |
| Help Center Service |  |  |  |  |  |
| AI Service Platform |  |  |  |  |  |
| Graph Service |  |  |  |  |  |
| Task Management Service |  |  |  |  |  |
| Identity Service |  |  |  |  |  |
| Open Platform Service |  |  |  |  |  |
| Search Service |  |  |  |  |  |
| AI Knowledge Base Service |  |  |  |  |  |
| Live Streaming Service |  |  |  |  |  |
| Directory Management Service |  |  |  |  |  |
| User Growth Service |  |  |  |  |  |
| Data Security Service |  |  |  |  |  |
| Compliance Service |  |  |  |  |  |
| Technical Support Service |  |  |  |  |  |
| Goal Management Service |  |  |  |  |  |


# Monitoring URLs
## Deletion Monitoring
[Internal Monitoring System URL]
## Recovery Monitoring
[Internal Monitoring System URL]


# 1. Pre-Drill Preparation Stage
## 1.1 Test Entity Migration Verification
The test owner confirms the ownership and data correctness of entities in each business line.

| Business Line | Test Owner | Is Entity Ownership Correct | Is Data Normal |
| --- | --- | --- | --- |
| Application Service A |  |  |  |
| Content Management Service |  |  |  |
| Foundational Platform Service |  |  |  |
| Video Collaboration Service |  |  |  |
| Calendar Service |  |  |  |
| Mail Service |  |  |  |
| Help Center Service |  |  |  |
| AI Service Platform |  |  |  |
| Graph Service |  |  |  |
| Task Management Service |  |  |  |
| Identity Service |  |  |  |
| Open Platform Service |  |  |  |
| Search Service |  |  |  |
| AI Knowledge Base Service |  |  |  |
| Live Streaming Service |  |  |  |
| Directory Management Service |  |  |  |
| User Growth Service |  |  |  |
| Data Security Service |  |  |  |
| Compliance Service |  |  |  |
| Technical Support Service |  |  |  |
| Goal Management Service |  |  |  |


# 2. Deletion Drill Execution Stage
## 2.1 Execute Data Deletion Operations
Trigger data deletion via API. Example process:
```curl
curl --location '{service_url}/create_deletion_task'     --header 'X-Jwt-Token: {auth_token}'     --header 'token: {access_token}'     --header 'Content-Type: application/json'     --data '{
    "task_name": "test_deletion_task",
    "le_deletion_param": {
        "locating_entities": [
            {
                "identity_key": "{entity_identifier}",
                "entity_type": {type},
                "creator_id": "{creator_identifier}"
            }
        ]
    }
}'
```

| Business Line | Execution Owner | Verification Owner | Deletion Completed |
| --- | --- | --- | --- |
| Application Service A |  |  |  |
| Content Management Service |  |  |  |
| Foundational Platform Service |  |  |  |
| Video Collaboration Service |  |  |  |
| Calendar Service |  |  |  |
| Mail Service |  |  |  |
| Help Center Service |  |  |  |
| AI Service Platform |  |  |  |
| Graph Service |  |  |  |
| Task Management Service |  |  |  |
| Identity Service |  |  |  |
| Open Platform Service |  |  |  |
| Search Service |  |  |  |
| AI Knowledge Base Service |  |  |  |
| Live Streaming Service |  |  |  |
| Directory Management Service |  |  |  |
| User Growth Service |  |  |  |
| Data Security Service |  |  |  |
| Compliance Service |  |  |  |
| Technical Support Service |  |  |  |
| Goal Management Service |  |  |  |


## 2.2 Monitor Deletion Progress
Confirm completion of deletion tasks for each business line.

| Business Line | Monitoring Owner | Verification Owner | Deletion Completed |
| --- | --- | --- | --- |
| Application Service A |  |  |  |
| Content Management Service |  |  |  |
| Foundational Platform Service |  |  |  |
| Video Collaboration Service |  |  |  |
| Calendar Service |  |  |  |
| Mail Service |  |  |  |
| Help Center Service |  |  |  |
| AI Service Platform |  |  |  |
| Graph Service |  |  |  |
| Task Management Service |  |  |  |
| Identity Service |  |  |  |
| Open Platform Service |  |  |  |
| Search Service |  |  |  |
| AI Knowledge Base Service |  |  |  |
| Live Streaming Service |  |  |  |
| Directory Management Service |  |  |  |
| User Growth Service |  |  |  |
| Data Security Service |  |  |  |
| Compliance Service |  |  |  |
| Technical Support Service |  |  |  |
| Goal Management Service |  |  |  |


# 3. Recovery Drill Execution Stage
## 3.1 Execute Data Recovery Operations
### Scenario 1: Full Data Recovery
Example process:
```curl
curl --location '{service_url}/create_restoration_task'     --header 'X-Jwt-Token: {auth_token}'     --header 'token: {access_token}'     --header 'Content-Type: application/json'     --data '{
    "task_name": "test_restoration_task",
    "strategy": {
        "schema_ids": [{schema_id}]
    },
    "le_restoration_param": {
        "locating_entities": [
            {
                "identity_key": "{entity_identifier}",
                "entity_type": {type},
                "creator_id": "{creator_identifier}"
            }
        ]
    }
}'
```

| Business Line | Execution Owner | Verification Owner | Recovery Completed |
| --- | --- | --- | --- |
| Application Service A |  |  |  |
| Content Management Service |  |  |  |
| Foundational Platform Service |  |  |  |
| Video Collaboration Service |  |  |  |
| Calendar Service |  |  |  |
| Mail Service |  |  |  |
| Help Center Service |  |  |  |
| AI Service Platform |  |  |  |
| Graph Service |  |  |  |
| Task Management Service |  |  |  |
| Identity Service |  |  |  |
| Open Platform Service |  |  |  |
| Search Service |  |  |  |
| AI Knowledge Base Service |  |  |  |
| Live Streaming Service |  |  |  |
| Directory Management Service |  |  |  |
| User Growth Service |  |  |  |
| Data Security Service |  |  |  |
| Compliance Service |  |  |  |
| Technical Support Service |  |  |  |
| Goal Management Service |  |  |  |


### Scenario 2: Partial Table / Key-Pattern Recovery
| Business Line | Target Table / Key Pattern | Execution Owner | Verification Owner | Recovery Completed |
| --- | --- | --- | --- | --- |
| Application Service A |  |  |  |  |
| Content Management Service |  |  |  |  |
| Foundational Platform Service |  |  |  |  |
| Video Collaboration Service |  |  |  |  |
| Calendar Service |  |  |  |  |
| Mail Service |  |  |  |  |
| Help Center Service |  |  |  |  |
| AI Service Platform |  |  |  |  |
| Graph Service |  |  |  |  |
| Task Management Service |  |  |  |  |
| Identity Service |  |  |  |  |
| Open Platform Service |  |  |  |  |
| Search Service |  |  |  |  |
| AI Knowledge Base Service |  |  |  |  |
| Live Streaming Service |  |  |  |  |
| Directory Management Service |  |  |  |  |
| User Growth Service |  |  |  |  |
| Data Security Service |  |  |  |  |
| Compliance Service |  |  |  |  |
| Technical Support Service |  |  |  |  |
| Goal Management Service |  |  |  |  |


## 3.2 Monitor Recovery Progress
### Scenario 1: Full Recovery Progress
| Business Line | Monitoring Owner | Verification Owner | Recovery Completed |
| --- | --- | --- | --- |
| Application Service A |  |  |  |
| Content Management Service |  |  |  |
| Foundational Platform Service |  |  |  |
| Video Collaboration Service |  |  |  |
| Calendar Service |  |  |  |
| Mail Service |  |  |  |
| Help Center Service |  |  |  |
| AI Service Platform |  |  |  |
| Graph Service |  |  |  |
| Task Management Service |  |  |  |
| Identity Service |  |  |  |
| Open Platform Service |  |  |  |
| Search Service |  |  |  |
| AI Knowledge Base Service |  |  |  |
| Live Streaming Service |  |  |  |
| Directory Management Service |  |  |  |
| User Growth Service |  |  |  |
| Data Security Service |  |  |  |
| Compliance Service |  |  |  |
| Technical Support Service |  |  |  |
| Goal Management Service |  |  |  |


### Scenario 2: Partial Recovery Progress
| Business Line | Target Table / Key Pattern | Monitoring Owner | Verification Owner | Recovery Completed |
| --- | --- | --- | --- | --- |
| Application Service A |  |  |  |  |
| Content Management Service |  |  |  |  |
| Foundational Platform Service |  |  |  |  |
| Video Collaboration Service |  |  |  |  |
| Calendar Service |  |  |  |  |
| Mail Service |  |  |  |  |
| Help Center Service |  |  |  |  |
| AI Service Platform |  |  |  |  |
| Graph Service |  |  |  |  |
| Task Management Service |  |  |  |  |
| Identity Service |  |  |  |  |
| Open Platform Service |  |  |  |  |
| Search Service |  |  |  |  |
| AI Knowledge Base Service |  |  |  |  |
| Live Streaming Service |  |  |  |  |
| Directory Management Service |  |  |  |  |
| User Growth Service |  |  |  |  |
| Data Security Service |  |  |  |  |
| Compliance Service |  |  |  |  |
| Technical Support Service |  |  |  |  |
| Goal Management Service |  |  |  |  |


# 4. Business Functional Acceptance Stage
Verify whether business functions are normal after recovery.

| Business Line | Acceptance Owner | Are Functions Normal |
| --- | --- | --- |
| Application Service A |  |  |
| Content Management Service |  |  |
| Foundational Platform Service |  |  |
| Video Collaboration Service |  |  |
| Calendar Service |  |  |
| Mail Service |  |  |
| Help Center Service |  |  |
| AI Service Platform |  |  |
| Graph Service |  |  |
| Identity Service |  |  |
| Search Service |  |  |


# 5. Core Data Deletion Verification Stage
Verify whether the core data of designated entities has been completely deleted.

| Business Line | Verification Owner | Is Core Data Completely Deleted |
| --- | --- | --- |
| Application Service A |  |  |
| Content Management Service |  |  |
| Foundational Platform Service |  |  |
| Video Collaboration Service |  |  |
| Calendar Service |  |  |
| Mail Service |  |  |


# Appendix
```
