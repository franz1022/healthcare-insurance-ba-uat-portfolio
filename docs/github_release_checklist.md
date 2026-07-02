# GitHub Release Checklist

## Repository QA

- [ ] `git status` shows a clean working tree
- [ ] All nine Case 03 tests pass
- [ ] Dashboard data-source check passes
- [ ] Portfolio release checker passes
- [ ] No Excel lock files beginning with `~$`
- [ ] No accidental files such as `-m`
- [ ] No real patient, member or production data
- [ ] No credentials, tokens or private endpoints
- [ ] README links open correctly
- [ ] PNG diagrams display correctly on GitHub

## Dashboard Evidence

- [ ] Overview screenshot added
- [ ] Payment-validation screenshot added
- [ ] Exception-detail screenshot added
- [ ] Screenshot links embedded in README
- [ ] Streamlit run instructions verified

## Suggested Repository Description

```text
Healthcare insurance BA, UAT, regression testing and Python data-validation portfolio with synthetic Excel reports and an interactive Streamlit dashboard.
```

## Suggested GitHub Topics

```text
business-analysis
uat-testing
data-validation
healthcare
insurance
python
pandas
excel
streamlit
regression-testing
```

## Final Verification Commands

```powershell
.\\.venv\\Scripts\\python.exe -m unittest `
  tests.test_case03_validation `
  tests.test_case03_dashboard `
  -v

.\\.venv\\Scripts\\python.exe -m scripts.check_case03_dashboard
.\\.venv\\Scripts\\python.exe -m scripts.check_portfolio_release

git diff --check
git status
```
