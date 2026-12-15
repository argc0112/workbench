# Mid- and Long-Term Stability Plan for Core Services of the Enterprise Collaboration Application

# Background
Two years ago, the team launched a systematic stability initiative and gradually improved service stability. The initial stage focused on preventing self-inflicted failures. Later, while continuing to deepen that direction, the team also strengthened disaster-recovery capabilities for infrastructure and critical downstream dependencies, entering a new phase of stability construction.

# Review of Historical Stability Initiatives
In the first year, an initial stability plan was defined, raising service stability from a basic level to a passing line. In the second year, a core-link review initiative was launched to address pain points with high propagation risk on the main path from an architectural perspective, while medium- and long-tail issues still require continuous governance.  
Through these initiatives, the stability of the core business improved significantly. Key measures included:  
Organization: establish a cross-team stability group responsible for horizontal stability management across the business;  
Shift left for stability: strengthen design reviews, gray-release standards, and the OnCall mechanism, with deep involvement from core owners;  
Failure detection: promote automated monitoring buildout, optimize alert rules to improve recall, and reduce noise through refined strategies;  
Diagnosis and mitigation: continue improving troubleshooting tools and conduct frequent emergency drills;  
Capability improvement: encourage participation in internal and external postmortems, summarize common root causes, and apply them in practice.

# Challenges That Still Remain
Infrastructure and core downstream failures can still bring down the main link: every year there are 1 to 2 major incidents caused by infrastructure faults, with storage failures having the most serious impact;  
User growth and demand iteration lead to traffic surges: the user base of the core business continues to expand, new features significantly increase request volume, and under resource-cost constraints the service often runs under high load, which may gradually expose historical design bottlenecks;  
Newly integrated businesses after organizational changes need stronger stability: some newly integrated businesses have experienced recent failures, breaking a long period without major incidents, and core storage alerts or even outages occur frequently as users grow;  
Relying on human "awareness" in process execution is risky: common postmortem actions such as "raise awareness" have limited effect and need to be replaced with tooling for monitoring and interception;  
Changes are still the primary trigger of incidents: design reviews are thorough, but there is still a lack of systematic stability design guidance, and some change-related issues still escape to production, so historical problems need to be revisited and current practices optimized.

# Mid- and Long-Term Goals
To address the challenges above, the following goals are proposed for the next 1 to 2 years:  
Substantially reduce the impact scope of infrastructure storage failures and critical downstream failures while keeping cost under control;  
Ensure the architecture can support 10x traffic growth;  
Eliminate incidents caused by self-owned changes.  
To achieve these goals, dedicated tracks are defined:  
Infrastructure storage disaster recovery: heterogeneous disaster recovery and database split to reduce blast radius;  
Disaster recovery for critical downstream failures: refine strong-weak dependency handling;  
Interception of self-owned change failures: stability design principles, stronger monitoring, tooling buildout, and mechanism improvement;  
Traffic response: architectural upgrades for high growth.

# Initiatives

| Goal | Category | Initiative | Stage Progress | Target | Current Status |
| --- | --- | --- | --- | --- | --- |
| Infrastructure storage disaster recovery | Storage DR | Static-resource storage disaster recovery | Overall solution completed, effect verified in some regions, and other regions are pending scheduling; disaster-recovery coverage continues to expand, including upload, download, preview, and other scenarios; component traffic-switch mechanism is being verified | Core links have disaster-recovery capability for storage failures, and service availability improves significantly during failures; common static-resource operations are supported; traffic switching is stable; hot-cold data separation reduces storage cost | In progress |
| | | Core business storage disaster recovery | Research has restarted, solution selection is complete, and development has entered the engineering stage; some modules are close to completion but temporarily stalled due to staffing shifts; related technical talent still needs to be cultivated for follow-up development | During storage failures, critical core-business operations such as creation and permission validation remain available | Under research |
| | Reduce blast radius | Large storage-cluster split | Cluster switching has been completed in some regions and operational risk is removed; migration is still in progress in other regions | Split high-load storage clusters to reduce the blast radius of failures and eliminate operational hidden risks | Partially completed |
| | | Storage architecture standardization | Non-standard storage architectures have been split, and a common hot-cold separation mechanism has been established; the initiative for async-link decoupling and isolation is advancing; storage-resource review and split continue | Resolve hidden risks in non-standard architectures; achieve environment isolation; reduce the blast radius of storage resources | In progress |
| Critical downstream failure disaster recovery | Strong-weak dependency refinement | Core business dependency governance | Mapping of strong dependencies is complete, and downgrade plans for some scenarios are under validation; progress is delayed due to staffing shifts | Main business remains unaffected when critical downstream failures occur; internal and external strong dependencies are resolved in stages | Not started |
| Architecture for traffic growth | Architecture upgrade | Foundational capability refactoring | Fully launched, with notable cost and performance gains; load-balancing issues have been resolved and stability has improved | Improve resource utilization and reduce cost; separate foundational capabilities from business-iteration modules; optimize performance of core interfaces | In progress |
| | | Static-resource architecture optimization | The simplified subgraph-model solution is fully launched and the results match expectations | Simplify the link model to reduce maintenance cost; reduce duplicate requests to improve stability; fix historical data to lower compatibility cost | Not started |
| | Core-scenario hardening | Data-sync stability governance | Core-link review is complete, governance validation for hotspot scenarios has passed, and storage-resource optimization is ongoing | Complete core-link review and governance; refactor and optimize modules with historical technical debt; build complete fallback and rate-limiting capabilities | In progress |
| | | Service-desk stability governance | The target is to reduce load on core storage and services | Identify and govern extreme risks to avoid cascading failures | In progress |
| | | Resource-utilization optimization | Top-of-the-hour scale-up and scale-down strategy is in pilot, and redundant-resource identification and scale-in are pending | Improve resource utilization and reduce cost | In progress |
| Self-owned change failure interception | Monitoring enhancement | Core-business alert governance | Monitoring coverage for critical scenarios has reached 100%; end-to-end monitoring capability is complete and can proactively detect user-side anomalies | Full alert coverage at the business dimension; end-to-end link alerts are online | In progress |
| | Tooling buildout | Stability tooling platform | Multi-dimensional rate-limiting tools are online; research on the SDK for big-key splitting is complete | Provide visualized rate limiting and selective cut-off capability; build traffic-identification and automated inspection tools | In progress |
| | Design principles | R&D capability improvement | Experience with foundational component usage is being accumulated | Form stability design principles and improve engineering design capability | In progress |
| | Mechanism improvement | Code review standards | CR standards are running in pilot mode | Land an effective code review mechanism | In progress |

# Final Notes: Aligning Awareness at the Cognitive Level
## Why Stability Matters
As a key entry point for enterprise collaboration, the core business has a broad impact surface. If failures occur, they affect not only user experience but also brand reputation. Stability construction must therefore be valued from a holistic perspective.

## Process Choice: Tools First, Process as the Bottom Line
The core business is different from businesses in an exploration phase and must balance efficiency and stability. Prefer automated tooling to replace manual process wherever possible and reduce cumbersome operations. Where tools do not yet cover a scenario, use necessary process to protect the bottom line, and regularly review and optimize it.

## Postmortem Culture
Encourage proactive postmortems, including both incident postmortems and phase postmortems for projects. Experience can be summarized regardless of success or failure. Incident postmortems should be timely, ideally after mitigation is completed, and should be blameless. They are an important path to capability improvement. At the same time, participation in internal and external postmortems is encouraged to broaden perspective.

# Follow-up Items
- Follow up on rate-limit threshold alerts  
- Handle link amplification issues  
- Advance remaining framework-upgrade items  
- Discuss code-quality improvement  
- Confirm storage characteristics  
- Incorporate rate-limiting tools into drills  
- Review business dependencies  
- Confirm the endpoint-monitoring plan  
- Scale in redundant resources  
- Advance remaining storage-architecture standardization items  

(Note: all specific project names, links, dates, and data have been removed, while preserving the general business logic and framework.)
