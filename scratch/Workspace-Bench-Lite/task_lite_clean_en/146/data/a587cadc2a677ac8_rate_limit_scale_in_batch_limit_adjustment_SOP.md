# [Collaboration Tool Rate Limiting] SOP for Batch Adjustment of Rate-Limit Values During Resource Scale-In

# Operation Steps:
Export the current rate-limiting system configuration: export it according to the interface recommended in the internal user manual. The exported spreadsheet must include the recommended rate-limit values after scale-in, related environment identifiers, and other required fields.

Confirm the new rate-limit values (single-instance rate limits only): developers check the designated column in the exported table [Developer-confirmed rate-limit value to be issued]. If the value is correct, no change is needed. If there is an issue, delete the existing value in the spreadsheet and update it with the value confirmed by the developers.

Configuration registration: register the request for batch updates of rate-limit values in the designated internal registration table. By default, the on-duty operations engineer for the week executes it at a fixed weekly time. For urgent requests, contact the corresponding on-duty engineer to discuss adjusting the execution time.
