"""Extent-style HTML report generator (no extra dependency needed).

Collect test results during a Pytest or Behave run, then call
``generate_report`` to write a dashboard-style HTML report similar to
ExtentReports: summary cards, pass/fail counts and a detailed test table
with status, duration and error details.

Usage:
    from utils.extent_report import ExtentReport

    report = ExtentReport(title="Playwright Python Automation Report")
    report.add_test(name="test_valid_login", status="pass", duration=1.23)
    report.add_test(name="test_invalid_login", status="fail",
                    duration=0.87, error="AssertionError: ...")
    report.generate("reports/extent-report.html")
"""

import html
import os
from datetime import datetime

STATUS_COLOURS = {
    "pass": "#00b894",
    "fail": "#d63031",
    "skip": "#fdcb6e",
}


class ExtentReport:
    def __init__(self, title="Automation Test Report", author="Ambika"):
        self.title = title
        self.author = author
        self.tests = []
        self.started_at = datetime.now()

    def add_test(self, name, status, duration=0.0, error="", steps=None):
        self.tests.append(
            {
                "name": name,
                "status": status.lower(),
                "duration": duration,
                "error": error,
                "steps": steps or [],
            }
        )

    @property
    def summary(self):
        total = len(self.tests)
        passed = sum(1 for t in self.tests if t["status"] == "pass")
        failed = sum(1 for t in self.tests if t["status"] == "fail")
        skipped = sum(1 for t in self.tests if t["status"] == "skip")
        pass_rate = round(passed / total * 100, 1) if total else 0
        return {
            "total": total,
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
            "pass_rate": pass_rate,
        }

    def generate(self, path="reports/extent-report.html"):
        s = self.summary
        rows = []
        for index, test in enumerate(self.tests, start=1):
            colour = STATUS_COLOURS.get(test["status"], "#636e72")
            steps_html = ""
            if test["steps"]:
                items = "".join(
                    f"<li>{html.escape(step)}</li>" for step in test["steps"]
                )
                steps_html = f"<ul class='steps'>{items}</ul>"
            error_html = (
                f"<pre class='error'>{html.escape(test['error'])}</pre>"
                if test["error"]
                else ""
            )
            rows.append(
                f"""
                <tr>
                  <td>{index}</td>
                  <td>{html.escape(test['name'])}{steps_html}{error_html}</td>
                  <td><span class="badge" style="background:{colour}">
                    {test['status'].upper()}</span></td>
                  <td>{test['duration']:.2f}s</td>
                </tr>"""
            )

        document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(self.title)}</title>
<style>
  body {{ font-family: Arial, Helvetica, sans-serif; margin: 0;
         background: #f4f6f9; color: #2d3436; }}
  header {{ background: #1e272e; color: #fff; padding: 24px 32px; }}
  header h1 {{ margin: 0 0 6px; font-size: 24px; }}
  header p {{ margin: 0; color: #b2bec3; font-size: 14px; }}
  .cards {{ display: flex; gap: 16px; flex-wrap: wrap;
            padding: 24px 32px 8px; }}
  .card {{ background: #fff; border-radius: 10px; padding: 18px 24px;
           min-width: 130px; box-shadow: 0 2px 8px rgba(0,0,0,.08);
           text-align: center; }}
  .card .value {{ font-size: 30px; font-weight: bold; }}
  .card .label {{ color: #636e72; font-size: 13px; margin-top: 4px; }}
  .bar {{ margin: 16px 32px; background: #dfe6e9; border-radius: 8px;
          height: 18px; overflow: hidden; }}
  .bar .fill {{ background: #00b894; height: 100%;
                width: {s['pass_rate']}%; }}
  table {{ width: calc(100% - 64px); margin: 8px 32px 32px;
           border-collapse: collapse; background: #fff;
           box-shadow: 0 2px 8px rgba(0,0,0,.08); }}
  th, td {{ padding: 12px 14px; border-bottom: 1px solid #ecf0f1;
            text-align: left; vertical-align: top; font-size: 14px; }}
  th {{ background: #1e272e; color: #fff; }}
  .badge {{ color: #fff; padding: 3px 10px; border-radius: 12px;
            font-size: 12px; font-weight: bold; }}
  .steps {{ margin: 8px 0 0; padding-left: 18px; color: #636e72; }}
  .error {{ background: #fff5f5; color: #c0392b; padding: 10px;
            border-radius: 6px; white-space: pre-wrap; font-size: 12px; }}
</style>
</head>
<body>
<header>
  <h1>{html.escape(self.title)}</h1>
  <p>Author: {html.escape(self.author)} |
     Executed: {self.started_at.strftime('%d %b %Y, %I:%M %p')}</p>
</header>
<div class="cards">
  <div class="card"><div class="value">{s['total']}</div>
    <div class="label">Total Tests</div></div>
  <div class="card"><div class="value" style="color:#00b894">{s['passed']}</div>
    <div class="label">Passed</div></div>
  <div class="card"><div class="value" style="color:#d63031">{s['failed']}</div>
    <div class="label">Failed</div></div>
  <div class="card"><div class="value" style="color:#e17055">{s['skipped']}</div>
    <div class="label">Skipped</div></div>
  <div class="card"><div class="value">{s['pass_rate']}%</div>
    <div class="label">Pass Rate</div></div>
</div>
<div class="bar"><div class="fill"></div></div>
<table>
  <tr><th>#</th><th>Test Name</th><th>Status</th><th>Duration</th></tr>
  {''.join(rows)}
</table>
</body>
</html>"""

        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as file:
            file.write(document)
        return path
