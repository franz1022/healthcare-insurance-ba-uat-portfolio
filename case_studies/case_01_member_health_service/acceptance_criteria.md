# Case 01 — Acceptance Criteria

## AC-001 — Successful Purchase and Account Creation

**Given** a visitor enters valid personal and payment information<br>
**When** payment completes successfully<br>
**Then** the system creates a member account<br>
**And** displays or sends an account-confirmation message<br>
**And** no duplicate account is created for the same successful transaction

## AC-002 — Failed Payment

**Given** a visitor submits invalid or declined payment information<br>
**When** the payment attempt fails<br>
**Then** no member account is created<br>
**And** the user receives a clear failure message

## AC-003 — Successful Login

**Given** an active member account exists<br>
**When** the member enters valid credentials<br>
**Then** the member portal opens successfully

## AC-004 — Invalid Login

**Given** the member enters invalid credentials<br>
**When** login is submitted<br>
**Then** access is denied<br>
**And** the member receives an appropriate error message

## AC-005 — Display Correct QR Code

**Given** the member is logged in and has an active plan<br>
**When** the member opens the clinic-registration page<br>
**Then** a valid QR code is displayed<br>
**And** the QR code is linked to the correct member and plan

## AC-006 — Load Member After QR Scan

**Given** clinic staff are logged in<br>
**And** the member presents a valid QR code<br>
**When** clinic staff scan the QR code<br>
**Then** the correct synthetic member and plan details are loaded

## AC-007 — Service Selection Order

**Given** the member record has loaded<br>
**When** clinic staff select service information<br>
**Then** insurer and service type can be selected<br>
**And** doctor is selected before benefit<br>
**And** only valid benefits for the selected doctor and service are available

## AC-008 — Successful Eligibility Request

**Given** all required service fields are valid<br>
**When** clinic staff submit eligibility<br>
**Then** API 1 receives the required member and service fields<br>
**And** the returned success result is displayed<br>
**And** consultation can proceed

## AC-009 — Failed Eligibility Request

**Given** the external service returns an ineligible or validation-failure result<br>
**When** the response is processed<br>
**Then** consultation is blocked<br>
**And** the failure reason is recorded<br>
**And** the case can be reviewed and retried

## AC-010 — Consultation Completion

**Given** eligibility is successful<br>
**When** the doctor completes the consultation<br>
**Then** the consultation result becomes available for submission

## AC-011 — Usage Record Update

**Given** the consultation result is complete<br>
**When** API 2 is submitted and processed successfully<br>
**Then** one usage record is created or updated<br>
**And** no duplicate record is produced

## AC-012 — View History

**Given** the usage record has been updated<br>
**When** the member opens service history<br>
**Then** the completed record is displayed with the correct service status

## AC-013 — Prevent Premature History Record

**Given** eligibility or consultation has not completed<br>
**When** the member opens history<br>
**Then** no completed usage record is shown for that unfinished service
