# General Experimental Environment Data Synchronization SOP

# Current Data Status Registration

| Experimental Environment | Status | Purpose | Database Type | Storage Service | Code Branch | User Roles | Data Scope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| test_env_1 | Disabled | Benchmark testing (ingestion: general encoder; retrieval: general encoder) | General DB 1 | Storage Service A (no link) | dev/branch_1 | Developer A, Tester B | Medium-sized document collection |
| test_env_2 | Disabled | Standby environment | General DB 2 | Storage Service B (no link) | dev/branch_2 | Developer B | Same as test_env_1 |
| test_env_3 | In use | Ingestion: LLM embedding; retrieval: LLM embedding + sparse | General DB 1 | Storage Service C (no link) | dev/branch_3 | Developer A, algorithm team | Large-scale document collection |
| test_env_4 | Disabled | Retrieval: LLM embedding + sparse | General DB 1 | - | dev/branch_1 | Tester B | Same as test_env_1 |


# Request Example
DataSyncRequest

```
{
    "Base": {
        "Extra": {
            "env": "test_env_3"
        }
    },
    "Head": {
        "TenantID": 0,
        "Auth": {
            "UserID": 10000
        }
    },
    "count": 100,
    "model_param": {
        "passage_language": "auto"
    },
    "passage_param": {
        "doc_param": {
            "disable_search_link": true,
            "enable_cross_tenant": false,
            "obj_ids": [],
            "searchable": true
        },
        "wiki_param": {
            "disable_search_link": true,
            "enable_cross_tenant": false,
            "node_tokens": [],
            "obj_ids": [],
            "searchable": true
        }
    },
    "query": "test document retrieval"
}
```

# Data Synchronization Process

## Synchronize from Scratch Based on Role Permissions
Refer to the general document guide.

### Confirm the data scope
Experimental environments have limited storage capacity, so only a portion of the data required for testing should be synchronized. Use documents within the evaluation account's permissions as an example.

### Extract document identifiers
After determining the evaluation account, obtain related request logs through the log system, extract document filter conditions (including different document types), and adjust the filtering logic to match the target data scope.

### Obtain authentication information and start synchronization
#### Document Type 1
Add the authentication logic to the filtering method in the sync script, adjust user permissions, group permissions, and other conditions, and start synchronization.

#### Document Type 2
To be added

### Monitor synchronization status
- Check message queue consumption
- Monitor the write progress of storage service data

### Verify data volume
- Confirm in the storage service that the data volume meets expectations
- Execute queries to verify document availability


## Synchronize Based on Existing Environment Data
Refer to the general document guide.

## Synchronize Specific Documents
Call the synchronization API in the target environment and specify the target document identifiers.


# Monitoring
- Check message queue backlog and consumption speed
- Monitor compute resource utilization
- Inspect error logs during synchronization


# Bottlenecks
| Type | Description |
| --- | --- |
| Rate limiting | Some rate-limit thresholds are low and affect synchronization speed; adjust according to actual conditions |
| Resource limits | Compute resources are limited and must be allocated reasonably to avoid overload |
| Storage capacity | The default storage service capacity is limited; adjust quotas if the limit is exceeded |


# Notes
- Rebuild the index after synchronization to ensure the data is searchable
- Historical data may remain after storage service cleanup; ensure overwrite logic takes effect
- Retry queue backlog may occur during synchronization and should be cleaned regularly


# Abort Method
- Scale down the number of environment instances to stop consumption
- Adjust the message queue consumer offset to the latest position


# Appendix
## Evaluation Data Supplement
If evaluation results are poor, key test data can be supplemented through the API.
The actual number of documents is large and must be processed in batches.
```
