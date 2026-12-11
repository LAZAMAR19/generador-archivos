# IT Tenaris

<br>

**Project:** Incident [NUMERO TICKET]


## Solution Specification

<br>

**&lt; [NUMERO SOLMAN], [TITULO]**

<br>

**Version 2.0**

© Tenaris Information Technology – Confidential. For internal use only.

---

[[_TOC_]]

---

# Solution Specification

**&lt; [NUMERO SOLMAN], [TITULO]**

> Use this specification when the change has limited complexity and requires a concise but complete view of business context, scope, solution, testing and key risks. Complete all mandatory sections with decision-oriented information and mark non-applicable items as **Not Applicable**, including a short justification.

# 🟩 1. Context & Objective

## 1.1 Business Context

> **Mandatory**  
> Briefly describe the business need, problem or opportunity, the affected users/processes, and the expected business outcome. This section must clearly explain why the change is being requested, including the business reason, pain point, risk, regulatory need, process limitation or decision criteria that justifies it. Avoid describing only what needs to be changed or what the solution will do.

<br>

## 1.2 Objective

Transferir la información del viaje [VIAJE ORIGEN]al nuevo viaje [VIAJE NUEVO] creado manualmente.

<br>

## 1.3 Impact

> **Mandatory**  
> Specify the business scope impacted by the change, including Business Unit, Profit Center, Company, Cost Center, plant, geography, process or user group when applicable. Clarify both the included and excluded scope if needed.

| Scope dimension | Impact description |
|---|---|
| Business Unit / Profit Center |Producción |
| Company / Cost Center |Tenaris Tamsa|
| Plant / Location / Geography |Veracruz |
| Process / User Group /Other |[NOMBRE DEL USUARIO AFECTADO] |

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
|[NUMERO TICKET] | [TITULO]|[SOLMAN]|[TITULO]|

## 2.2 Application / Module

| Application | Module | Platform |
|---|---|---|
|TAM-SMA|ALL|Visual/Oracle|

## 2.3 Existing reference solution

> **Optional**  
> Include previous related tickets or solution proposals when they can provide useful background or support reuse of an existing approach.

| Requirement nr | Requirement Title | Solution Proposal Nr | Solution Proposal Title |
|---|---|---|---|
|9079235|Transferencia de datos de viaje SMA|8000169605|Transferencia de datos de viaje SMA|

# 🟩 3. Functional Specification

Ticket: [NUMERO TICKET]

Muy buenos días, solicito de su apoyo para realizar el traspaso del peso bruto e imágenes a un nuevo viaje SMA ya que no se generó documento SAP en un viaje previamente generado, también se pide que en ese nuevo viaje se deje hasta los pasos que se marcan a continuación en la imagen, de ante mano saludos.


## 3.1 Description

El viaje SMA **[VIAJE ORIGEN]** presentó error durante la generación del documento SAP, quedando en estado de error de apertura. Se solicitó transferir las evidencias fotográficas y el peso bruto al nuevo viaje **[VIAJE NUEVO]**, para continuar la operación desde dicho viaje. El nuevo viaje que se nos compartió es el siguiente:


Obtención de los movimientos registrados en el viaje origen para identificar los movimientos EVF y PBT que contienen la información a transferir.
~~~SQL
SELECT *
FROM SMA_OWNER.SMA_TRAVEL_MOVEMENTS
WHERE SCRAP_TRAVEL_ID = [VIAJE ORIGEN]
ORDER BY CREATED_DATE;
~~~


Se identificaron las evidencias fotográficas registradas en el viaje origen.
~~~SQL
SELECT E.*
FROM SMA_OWNER.SMA_TRAVEL_EVIDENCE E
WHERE E.MOVEMENT_ID = (
    SELECT MOVEMENT_ID
    FROM (
        SELECT MOVEMENT_ID
        FROM SMA_OWNER.SMA_TRAVEL_MOVEMENTS
        WHERE SCRAP_TRAVEL_ID = [VIAJE_ORIGEN]
          AND MOVEMENT_TYPE = 'EVF'
        ORDER BY CREATED_DATE
    )
    WHERE ROWNUM = 1
);
~~~

Se obtuvo la información correspondiente al peso bruto registrado en el viaje origen.
~~~SQL
SELECT *
FROM SMA_OWNER.SMA_TRAVEL_WEIGHT
WHERE MOVEMENT_ID =
(
    SELECT MOVEMENT_ID
    FROM SMA_OWNER.SMA_TRAVEL_MOVEMENTS
    WHERE SCRAP_TRAVEL_ID = [VIAJE_ORIGEN]
      AND MOVEMENT_TYPE = 'PBT'
);
~~~

Se validaron los movimientos existentes en el nuevo viaje antes de realizar la intervención.
~~~SQL
SELECT *
FROM SMA_OWNER.SMA_TRAVEL_MOVEMENTS
WHERE SCRAP_TRAVEL_ID = [NUEVO VIAJE]
ORDER BY CREATED_DATE;
~~~

Lo primero que se realizara será crear el movimiento EVF.

> **Solution detail** 

Se aplicará el siguiente SP crear el movimiento de toma de evidencias fotográficas en el viaje destino para asociar las imágenes transferidas.

~~~sql
AQUI SE PONE LO DEL ARCHIVO SOURCE PROCEDURE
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
