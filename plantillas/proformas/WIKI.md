# IT Tenaris

<br>

**Project:** Incident [NUMERO TICKET] 


## Solution Specification

<br>

**&lt; [NUMERO SOLMAN], [TITULO];**

<br>

**Version 2.0**

© Tenaris Information Technology – Confidential. For internal use only.

---

[[_TOC_]]

---

# Solution Specification

**&lt;[NUMERO SOLMAN], [TITULO]**

> Use this specification when the change has limited complexity and requires a concise but complete view of business context, scope, solution, testing and key risks. Complete all mandatory sections with decision-oriented information and mark non-applicable items as **Not Applicable**, including a short justification.

# 🟩 1. Context & Objective

## 1.1 Business Context

> **Mandatory**  
> Briefly describe the business need, problem or opportunity, the affected users/processes, and the expected business outcome. This section must clearly explain why the change is being requested, including the business reason, pain point, risk, regulatory need, process limitation or decision criteria that justifies it. Avoid describing only what needs to be changed or what the solution will do.

<br>

## 1.2 Objective

[OBJETIVO]

## 1.3 Impact

> **Mandatory**  
> Specify the business scope impacted by the change, including Business Unit, Profit Center, Company, Cost Center, plant, geography, process or user group when applicable. Clarify both the included and excluded scope if needed.

| Scope dimension | Impact description |
|---|---|
| Business Unit / Profit Center |Producción |
| Company / Cost Center |Tenaris Tamsa|
| Plant / Location / Geography |Veracruz |
| Process / User Group /Other | [NOMBRE DEL USUARIO AFECTADO] |

## 1.4 Out of scope

> **Mandatory**  
> Describe what is explicitly excluded from this solution to avoid ambiguity in expectations, design decisions and testing scope.

<br>

# 🟩 2. General Definitions

> **Mandatory**  
> Identify the source requirement or ticket related to this solution, including the linked solution proposal and the affected application or module. This section ensures traceability between the original request and the proposed solution.

## 2.1 Requirement

| Requirement nr | Requirement Title | Solution Proposal Nr | Solution Proposal Title |
|---|---|---|---|
|[NUMERO TICKET] |[TITULO]|[NUMERO SOLMAN]|[TITULO]|

## 2.2 Application / Module

| Application | Module | Platform |
|---|---|---|
|TPS-CECO|ALL|Visual/Oracle|

## 2.3 Existing reference solution

> **Optional**  
> Include previous related tickets or solution proposals when they can provide useful background or support reuse of an existing approach.

| Requirement nr | Requirement Title | Solution Proposal Nr | Solution Proposal Title |
|---|---|---|---|
| 9099277 | Asignar proformas a Viaje del CECO 26840 | 8000170019| Asignar proformas a Viaje del CECO 26840 |

# 🟩 3. Functional Specification

[TEXTO DEL USUARIO]

[TABLA SOLICITUD]

[IMAGEN TICKET]

## 3.1 Description

Se valida la información asociada al Packing List **[PACKING LIST]** en TPS CECO para identificar las partidas que no tienen una proforma relacionada. Posteriormente se obtienen las proformas correspondientes mediante la consulta de cada remisión y se determina la asociación correcta para cada MTC.
~~~SQL
select d_idcertificado,
       c_idcv,
       c_idpackinglist,
       c_idcvpartida,
       q_udcplaneadas,
       n_pro_forma,
       n_remito
from CCO.SGC_W12_DETALLEPACKINGLIST
where c_idpackinglist in ([PACKING LIST SQL])
  and n_pro_forma is null;
~~~
[IMAGEN CONSULTA]

Se valida la información asociada al Packing List [PACKING LIST] en TPS CECO para identificar las partidas que no tienen una proforma relacionada. Como resultado de la validación se identificaron los siguientes registros sin proforma asociada:

[TABLA VALIDACION]

Por parte del servidor LINUX se realizó la búsqueda de las proformas correspondientes a cada remisión identificada.

[BLOQUES REMISION]

Posteriormente se realizó la búsqueda de las proformas asociadas a cada remisión para determinar la relación correcta a registrar en TPS. 

[TABLA PROFORMAS]

> **Solution detail** 

Se aplicará el siguiente SP para asociar las proformas correspondientes al viaje [VIAJE]:

~~~sql

[SOURCE PROCEDURE]
~~~

**Respaldos:**

## 3.2 Key scenarios

> **Mandatory**  
> Identify the key business scenarios, including the business situation, expected behavior and rationale for each scenario.

| # Id | Business Scenario | Business Process |
|---|---|---|
| | | |

# 🟩 4. Data & Integration

## 4.1 Data objects

> **Optional**  
> List the main data objects created, modified, consumed or impacted by the solution, including only those relevant for design, integration, testing or auditability.

<br>

## 4.2 Interfaces involved

> **Optional**  
> List the interfaces or data flows created, modified or impacted by the solution, including source system, target system, flow name and type when relevant for design, testing or impact analysis.

| # Id | Source system | Target system | Interface/flow name | Type |
|---|---|---|---|---|
| | | | | |

# 🟩 5. Non-functional requirements

> **Optional**  
> Complete this section only when the change has relevant non-functional considerations such as performance, security, availability, logging, error handling, scalability or compliance. The objective is to make quality expectations explicit so they can be reviewed, designed and tested when applicable.

<br>

# 🟩 6. Test cases

> **Mandatory. Traceability criteria.**  
> Each test scenario should be linked to a requirement or business scenario and include the expected result and evidence needed to confirm successful validation. Test cases should validate both the expected system behavior and the business rationale behind the rule or condition when applicable.

## 6.1 Functional Execution Conditions

> Describe the functional tests required to validate that the change was implemented correctly, covering the main positive, negative and exception scenarios where applicable. If no test is needed, indicate **Not Applicable** and justify why.

<br>

## 6.2 Test Scenario

| # Id | Test Cases Description | Input Data | Step to Follow | Expected Result |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

# 🟩 7. Dependencies & risks

> **Optional**  
> List dependencies, assumptions and risks that may affect delivery, testing, deployment, auditability or business adoption, including the owner or mitigation when known.

## 7.1 Dependencies & assumptions

<br>

## 7.2 Risks

<br>

# 🟩 8. Technical notes

> **Optional**  
> Description of the technical definitions, architecture notes or technical constraints.

## 8.1 Technical definitions

<br>

---

© Tenaris Information Technology – Confidential. For internal use only.
