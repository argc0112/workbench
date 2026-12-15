# Weekly Meeting of the Enterprise Office Software Stability Group Q2
Q2 objective: [Q1 Stability Report and Q2 Objective Sync for Enterprise Office Software]
People map: [Members of the Stability and Cost Governance Project Group]
Q2 dashboard: [Q2 Incident Dashboard]

# Weekly Meeting Notes
Recording:
AI notes:

## Attendance Sheet
| Role | Placeholder | Check-in | Business Line | Owner (POC) | Check-in |
| --- | --- | --- | --- | --- | --- |
| Cross-functional partner | Member A |  | Business Line 1 | Member B |  |
| Member C (leave) |  | Business Line 2 | Member D (leave) |  |  |
| Member E |  | Member F (leave) |  |  |  |
| Member G |  | Business Line 3 | Member H |  |  |
| Incident operations | Member I, Member J |  | Business Line 4 | Member K |  |
| MTTR and hotspots | Member L |  | Business Line 5 | Member M |  |
| Change management | Member N (leave) |  | Private deployment | Member O (leave) |  |
| Drill | Member P |  | Member Q (leave - component split in a project) |  |  |
| Member R |  | Member S (leave - a migration drill) |  |  |  |
| Risk governance | Member T |  | Business Line 6 | Member U (leave) |  |
| Infrastructure stability | Member V |  | Open Platform | Member W |  |

## Incidents This Week
### Last Week's TODO
[Postmortem for a third-party rate limit issue triggered by a traffic surge in a service], and discuss mitigation with the related team for the approval-flow setting issue of "approving your own process".
A certain alert did not affect users but still introduced risk. A database bug caused a long overall MTTR, so related infrastructure risks need attention.
All bugs and related rate-limiting needs have been scheduled in [Enhanced Proxy Rate Limiting Capability]. Delivery will start in Q3, and short-term mitigation still depends on operational experience.

### This Week's TODO

## 1. Topics and Information Sync This Week
A quick discussion on MQ rate limiting and pressure testing MQ traffic.
[Enterprise Office Software Incident Accountability Standard v2.1]
If a dependent party's activity or new requirement is not communicated to the relied-on party in advance, or the traffic estimation error exceeds 30%, causing the relied-on system to be unable to bear the load, responsibility lies with the dependent party; otherwise responsibility lies with the relied-on party.
Background: under the goal of improving resource utilization, assign resource-allocation priority levels for disaster recovery and emergency scenarios, so that core services receive capacity expansion first when resources are insufficient.
R&D action: check whether existing service-level labels are correct and add labels for unlabeled services.
Announcement sheet: [Service Level and Resource Document Repository]
Announcement deadline: end of a certain month

## 2. Governance Progress of High-Risk Items
[Progress of High-Priority Stability Risk Governance from Q1 to Q2]

## 3. Stability Honor Roll and Watch List
| Topic | Honor Roll | Watch List |
| --- | --- | --- |
| MTTR and traffic hotspots [Q2 MTTR Statistics Details] | MTTR 30-minute compliance in the past 7 days: P-level incidents, P0 on-call, UAlarm emergencies, and hotspot P-level incidents all met the target | MTTR 30-minute compliance in the past 7 days: one business in UAlarm had slow message consumption due to locking logic and improved after parameter tuning; another business had a long MTTR because of abnormal task environment behavior that filled up disk space |
| Change management |  |  |
| Drills |  |  |
| Hot dependency risk governance |  |  |
| Dual data-center disaster recovery buildout |  |  |
| Long-term risk governance | Top 3 QoQ decreases in Q2 increment: multiple modules reduced code, SQL, and architecture risks; modules with high MR fix rates | Top 3 QoQ increases in Q2 increment: multiple modules increased code, SQL, and architecture risks; modules with many unresolved MR issues |

## 4. Key Progress Items (Read and Comment)
### Monitoring response and hotspot prevention
Hotspot prevention: see [High-Risk Governance Initiative] for details.
Monitoring response: none for now.

### Change management
Key Q2 metrics: 0 red-line, low-level, and repeated change incidents; 0 external change incidents; 100% internal compliance with change standards.
Risk governance: three new black-screen changes in the middle platform have completed integration with the change platform.
Core progress in change engineering capability: the technical solution for change interception is completed and has been deployed in one environment; joint debugging with related teams is planned this week. Joint debugging for high-risk SQL has been postponed to mid-July. Slot-tiered gray release has completed its pilot.

### Drills
Routine drills: focused on top hotspots, historical failures and high-risk items, and self-owned risks; each business line is progressing well.
Red-blue offensive and defensive drills: the plan is complete and a large-scale assessment has been carried out. Multiple drills have been executed, and the defense success rate is relatively high.
Joint infrastructure drills: the plan is complete and an abnormal-component drill has been carried out. Business-side behavior matched expectations.
Platform capability building: platform-based construction of the drill repository is complete, covering risk, runbook, and drill closed loops. The MVP version of automated drills has also been completed.

### Long-term risk governance
Program target: by the end of Q4, reduce the number of risks by 30% compared with the beginning of Q1, and reduce the number of related incidents by 50% compared with last year.
Background and data: [Long-Term Risk Governance Initiative]
Progress this week: follow-up on fluctuations in code risk data and statistics on risk growth rates across dimensions.

## 5. Private Deployment
### Failures and KAOC: [Postmortem of a business outage caused by a customer's infrastructure issue]
### Major version upgrade: [Master Schedule of Delivery and Upgrade for KA Projects]. Multiple customer upgrades have completed without issues, and one customer is being upgraded this week.
### PAAS component risk governance: one component completed the development of a blocking and white-screen prevention capability and monitoring is now online. Redis-related detection testing is complete and is expected to go live next week.
### Change control: version 1 of the MySQL operations platform is complete. The standard edition goes live this week, and the production environment goes live next week.
... (Other weekly meeting content should be handled similarly. Keep the structure and anonymize specific information.)
```
