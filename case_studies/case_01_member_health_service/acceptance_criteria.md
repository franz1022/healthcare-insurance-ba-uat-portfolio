# Case 01 — Acceptance Criteria

## AC-001 — Successful Plan Purchase

Given a visitor has entered valid personal and payment information,  
When the payment is completed successfully,  
Then the system creates a member account,  
And the visitor receives an account-confirmation message.

## AC-002 — Successful Member Login

Given a member account is active,  
When the member enters valid login credentials,  
Then the member portal opens successfully.

## AC-003 — Display QR Code

Given the member is logged in,  
When the member opens the clinic registration QR-code page,  
Then the system displays a valid QR code linked to the correct member record.

## AC-004 — Eligibility Request

Given clinic staff have scanned the member QR code,  
And selected insurer, service type, doctor and benefit,  
When clinic staff submit the eligibility request,  
Then the platform sends the request to the eligibility service,  
And displays the returned result.

## AC-005 — Consultation and Usage Record

Given eligibility is successful,  
When the doctor completes the consultation and the result is submitted,  
Then the platform updates the member usage record,  
And the member can view the completed record in history.
