# PyTest Web Automation Framework with Allure Reporting

This is a complete PyTest-based automation framework for UI (Selenium) and API testing,
now integrated with Allure reports.

## Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run tests with Allure results output:
   ```bash
   pytest --alluredir=results/allure
   ```

3. Generate and serve the report:
   ```bash
   allure serve results/allure
   ```
