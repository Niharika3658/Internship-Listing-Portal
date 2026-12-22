# Manual test cases

| Test ID | Scenario | Expected result |
|---|---|---|
| TC_INTERN_01 | Search for `design` | Only matching design internships are shown |
| TC_INTERN_02 | Filter location Chennai and work mode Hybrid | Only matching internships are shown |
| TC_INTERN_03 | Submit application with valid data | Record is saved and confirmation/application ID is shown |
| TC_INTERN_04 | Submit with invalid email | Error is shown; application is not saved |
| TC_INTERN_05 | Apply twice to the same internship with the same email | Second application is blocked with a clear message |
| TC_INTERN_06 | Open a detail page with a non-existing ID | Internship not found message is shown; app does not crash |
| TC_INTERN_07 | Clear all filters | All internships are displayed again |
| TC_INTERN_08 | Restart server and reload | Saved application records remain in SQLite database |

Record actual result as Pass/Fail after running each test.
