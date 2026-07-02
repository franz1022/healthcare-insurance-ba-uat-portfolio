# Case 02 — Regression Summary

## Regression Objective

Validate that the previous-year auto-hide rule improves the current working queue without removing historical traceability or breaking current-year order processing.

## Regression Scope

- Active Orders visibility
- Pending Payment visibility
- History retention
- Order-detail accuracy
- Action-button states
- Checkout success and failure
- Duplicate-processing prevention
- Cross-view status movement
- Search and date filters
- Export consistency

## Exit Criteria

Regression is considered complete when:

- All critical visibility rules pass.
- Previous-year unpaid orders are absent from current working views.
- Previous-year records remain available in History.
- Current-year actionable orders remain visible.
- Payment status transitions are consistent.
- Export results match the selected portal view.
- No critical or high-severity defect blocks the main order workflow.

## Synthetic Portfolio Conclusion

The accompanying workbook contains fictional execution results. It demonstrates how a BA or UAT analyst can connect a business rule to test coverage, defects, retesting and a release recommendation.
