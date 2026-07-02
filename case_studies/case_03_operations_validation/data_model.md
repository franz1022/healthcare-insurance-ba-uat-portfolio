# Case 03 — Synthetic Data Model

## Workbook

`data/synthetic/case03_operations_input.xlsx`

## Sheet: Payment_Records

| Field | Description |
|---|---|
| Record_ID | Synthetic unique service or payment record |
| Member_ID | Synthetic member identifier |
| Insurer_Code | Synthetic insurer reference |
| Plan_Type | GM or Non-GM |
| Clinic_ID | Clinic reference |
| Doctor_ID | Doctor reference |
| Service_Type | GP, SP or TMC |
| Benefit_Code | Benefit reference |
| Service_Date | Date healthcare service was provided |
| Transaction_Date | Date payment transaction was recorded |
| Voucher | Synthetic voucher reference |
| Payment_to_Clinic | Reported clinic payment |
| Non_GM_Crosscheck | Required TRUE flag for Non-GM records |
| Email | Synthetic member email |
| Account_Status | Active, Inactive or Pending |

## Sheet: Agreed_Fee_Master

Defines the expected agreed fee for a valid combination of insurer, plan type, clinic, doctor, service type and benefit.

## Sheet: Clinic_Master

Defines valid clinics and active status.

## Sheet: Doctor_Master

Defines valid doctors, assigned clinic, service type and active status.

## Sheet: Account_Verification

Contains synthetic account-verification scenarios such as login failure, unregistered email, male-account restriction, successful verification and missing information.

## Sheet: Master_Field_Source

Contains synthetic OCR output and master-field values for text, date and numeric comparison.

## Key Relationships

```text
Payment_Records.Clinic_ID
→ Clinic_Master.Clinic_ID

Payment_Records.Doctor_ID
→ Doctor_Master.Doctor_ID

Payment_Records.Doctor_ID + Clinic_ID
→ Doctor-to-clinic relationship

Payment_Records composite fee key
→ Agreed_Fee_Master composite fee key
```
