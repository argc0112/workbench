# SOP for Banning Non-Compliant Applications on the Platform

| Business Line | Owner | Security Owner |
| --- | --- | --- |
| Business Line A | Corresponding business line owner group | Corresponding security contact |
| Business Line B | Corresponding business line owner group | Corresponding security contact |
|  |  |  |


# 1. Purpose
Standardize the operating process for banning non-compliant applications on the platform so that violations can be handled promptly, accurately, and appropriately when discovered, thereby ensuring platform security and normal operation.


# 2. Scope
Applies to the platform risk-control department's process for banning applications that send non-compliant information.


# 3. Detailed Process

## (1) Monitoring System Detects Non-Compliant Information
Information monitoring: The platform monitoring system monitors application content such as text, images, and links in real time and performs compliance checks.
Violation determination: If the content sent by an application contains sensitive content prohibited by laws, regulations, or platform rules (such as national security issues, pornography, violence, fraud, etc.), the system automatically records relevant violation data (such as number of items and duration). When the violation reaches a preset threshold (for example, the number of violations within a certain period reaches the threshold), a violation alert is triggered.


## (2) Emergency Handling
Risk assessment: After receiving an alert, risk-control personnel analyze the nature of the violation, severity of harm, scope involved, and other factors, including:
- Whether the violation data has reached the emergency threshold
- Whether platform operation is affected (such as system congestion or information leakage)
- Whether it is a severe violation (such as fraud or virus links)
- Whether there is a risk of further spread
- Whether user complaints are consistent with monitoring results

Decision output: If a ban is required, determine the ban start time (scheduled time) and duration (permanent or temporary for a certain number of days); if no action is required, record it and continue monitoring.
Implementation decision: Execute the ban at the scheduled time, including disabling the application and closing API permissions.


## (3) Record and Sync the Result
- Automatically notify the application developer.
- Record and archive ban logs (time, steps, tools).
- Sync the following to the business line owner and security contact: application identifier, owning entity, violation details, reason for the ban, and duration.


## (4) Analyze the Impact Scope
Related business line analysis:
- Owning entity information: Query registration information to obtain the nature of the entity.
- Whether it is a key customer: Confirm with the customer department.
- Customer manager: Obtain from the customer system.
- Impact scope: Count active users and analyze application functions and dependencies.


## (5) Notify Relevant Personnel
- Customer manager: Inform them of the violation and ban details, and remind them to communicate and explain.
- Customer service team: Provide ban information and prepare unified scripts (including apology, reason, and progress).


## (6) Follow-Up
- The customer manager collects feedback from the owning entity and submits an appeal if any.
- Risk control monitors platform operation and evaluates the effectiveness of the ban.
- Archive process documents and retain them as required.


# External Communication Scripts
1. Developer script:
Your application (identifier: [placeholder]) has recently sent non-compliant information and has been banned under the agreement (duration: [placeholder]). Please complete rectification before [placeholder]. Further violations will result in a permanent ban.

2. User inquiry script:
The current application (identifier: [placeholder]) has been banned due to violations (duration: [placeholder]). Related capabilities are temporarily unavailable, and we have contacted the developer for rectification.

3. Entity administrator script:
The application (identifier: [placeholder]) under the entity you are responsible for has been banned due to violations (duration: [placeholder]). Please urge the developer to complete rectification. Further violations will result in a permanent ban.
