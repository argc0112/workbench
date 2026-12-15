# [General Platform] Alignment of Stability Construction Ideas (WIP)

# Problems

## Release Control Issues (including Process A / Process B)
Related postmortem document
Related guiding-principles document

![Related guiding-principles document: there are many long-tail service units and business scenarios, so a complete inventory and clear prioritization are required](img_0.png)

## There are many long-tail service units and business scenarios, so a complete inventory and clear prioritization are required
Long-tail service stability governance plan document

![Long-tail service stability governance plan document: there are many legacy defects](img_1.png)

## There are many legacy defects

## A high number of weekly on-call responses
There is also suspicion that some issues are being investigated and diagnosed without going through the formal process, which consumes engineering effort.

![Suspected cases that did not go through the formal process for issue investigation and diagnosis; code merge request unit-test coverage standard](img_2.png)

## Code merge request unit-test coverage standard
The unit-test coverage standard may be 40%, and the integration-test standard may be 60%.

## Feedback from Internal Interviews
The two biggest risks are Core Module A and Core Module B.
The key issue identified last year was the lack of various mitigation methods.
The key issue identified this year is that engineering and testing teams do not understand the core links well enough, especially Core Module A and Core Module B.
Engineers often make basic mistakes because their understanding is insufficient.
Requirements for technical review are relatively low, and many critical items are not covered.
Engineering and testing teams also set low expectations for each other.
Foundational work such as strong-weak dependency mapping and failure drills has barely been carried out. Only Core Module B has made a preliminary attempt, and the depth is still insufficient.

# Improvement Plan

## Overall Approach
There are many existing issues, while incremental issues are not being controlled effectively.
All directions have seen some attempts, but execution is incomplete.
Entry strategy: stop the bleeding first, solve urgent issues before addressing root causes.
Concepts / culture / awareness / standards buildout?
Technical owners and business owners of each area should take the lead and align expectations through review and postmortem stages.
Governance scope:
Prioritize resources and supporting components related to core scenarios in key business areas.
Lower the priority of other long-tail services and business scenarios, with a long-term option to transfer or merge them.
Phase 1: build monitoring and mitigation capability.
Monitoring and alert governance, on-call optimization, communication-group categorization, and coverage improvement.
Service tree / feature tree governance.
Mitigation capability buildout: change control, higher unit-test gating, stability weekly reports, and gray-release capability.
Phase 2: sort out and optimize system architecture.
Link mapping and issue discovery, including hotspots and unreasonable design.
Phase 3: eliminate extreme risks.
Blast-radius control.

## Phase 1: Monitoring and Mitigation Capability Buildout

| Governance Direction | Governance Action | Expected Benefits and Outcomes | Progress |
| --- | --- | --- | --- |
| Process mechanism | Raise the unit-test coverage gate for code merge requests to 60% | Move risk interception earlier to the coding stage |  |
| Code-merge checklist review | Improve code quality |  |  |
| Stability weekly-report mechanism | Sync alerts and system risks every week and align stability progress across businesses |  |  |
| Review existing engineering process standards | Reduce unnecessary process and lower engineering burden |  |  |
| Change control | Build platform gray-release capability | Changes can be validated through pre-release and gray-release stages |  |
| Define related ramp-up standards | Strengthen release-stability awareness and control ramp-up rhythm |  |  |
| Monitoring and alert governance | Sort out and adjust the service tree / feature tree |  |  |
| Alert-group categorization optimization |  |  |  |
| Alert / on-call mechanism optimization |  |  |  |
| Improve coverage of foundational alert rules |  |  |  |
| Alert noise reduction and defect governance (long term) |  |  |  |
| Mitigation capability buildout | Check coverage of gateway / cluster / method-level rate limiting |  |  |
|  | Check and drill hotspot-handling capability |  |  |

## Phase 2: System Architecture Review and Optimization

|  |  |  |  |
| --- | --- | --- | --- |
|  |  |  |  |
|  |  |  |  |

## Phase 3: Eliminate Extreme Risks

# Reference Materials
Documents related to quality and risk inspections
Documents related to SLA inventory for core scenarios
Documents related to the stability risk management checklist
Documents related to issue analysis
Documents related to mitigation capability inventory
Documents related to defect and on-call statistics
Documents related to code-merge-request unit tests
Documents related to on-call analysis
Documents related to back-end defect and on-call statistics
