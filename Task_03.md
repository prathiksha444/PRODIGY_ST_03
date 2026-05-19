# Automated Login Test Cases - SauceDemo

| **Test ID** | **Test Description**        | **Preconditions** | **Test Steps**                          | **Expected Result** | **Actual Result** | **Status** |
|-------------|-----------------------------|------------------|-----------------------------------------|---------------------|------------------|------------|
| TC_LOGIN_01 | Valid login credentials     | Site open        | Enter `standard_user` / `secret_sauce`  | Redirect to products page | Products page loads | Pass |
| TC_LOGIN_02 | Invalid username            | Site open        | Enter `invalid_user` / `secret_sauce`   | Error message shown | Error shown | Pass |
| TC_LOGIN_03 | Invalid password            | Site open        | Enter `standard_user` / `wrong_pass`    | Error message shown | Error shown | Pass |
| TC_LOGIN_04 | Empty username field        | Site open        | Leave username blank, enter password    | Error message shown | Error shown | Pass |
| TC_LOGIN_05 | Empty password field        | Site open        | Enter username, leave password blank    | Error message shown | Error shown | Pass |
| TC_LOGIN_06 | Both fields empty           | Site open        | Leave both fields blank, click login    | Error message shown | Error shown | Pass |
