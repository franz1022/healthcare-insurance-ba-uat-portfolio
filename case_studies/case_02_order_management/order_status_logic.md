# Case 02 — Order Status and Visibility Logic

## Visibility Matrix

| Order Year | Order Status | Active Orders | Pending Payment | History Orders | Actionable |
|---|---|---:|---:|---:|---:|
| Current year | Active / Processing | Yes | No | Optional | Yes |
| Current year | Pending Payment | No or configurable | Yes | Optional | Yes |
| Current year | Paid / Completed | No | No | Yes | No |
| Current year | Cancelled | No | No | Yes | No |
| Previous year | Pending Payment | No | No | Yes | No |
| Previous year | Paid / Completed | No | No | Yes | No |
| Previous year | Cancelled | No | No | Yes | No |

## Decision Logic

```text
Is the order from the current operating year?
├── Yes
│   ├── Pending Payment → Pending Payment view
│   ├── Active / Processing → Active Orders view
│   └── Paid / Completed / Cancelled → History Orders
└── No
    └── History Orders only
```

## Action Rules

| Status | Open Detail | Checkout | Retry Payment | Edit | Historical Read-Only |
|---|---:|---:|---:|---:|---:|
| Active / Processing | Yes | No | No | Configurable | No |
| Pending Payment | Yes | Yes | Yes after failure | Configurable | No |
| Paid / Completed | Yes | No | No | No | Yes |
| Cancelled | Yes | No | No | No | Yes |
| Previous-year Pending Payment | Yes in History | No | No | No | Yes |

## Export Rule

The export should use the same data-selection rules as the current portal view:

```text
Selected View
+ Date Rule
+ Status Filter
+ Search Filter
= Exported Record Set
```

A current working-view export must not reintroduce previous-year unpaid records that were hidden from the portal list.
