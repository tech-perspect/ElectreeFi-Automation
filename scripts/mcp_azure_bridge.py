import os
import sys
import subprocess
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ElectreeFi-QA-Automation-Bridge")

AZURE_ORG_URL = os.environ.get("AZURE_DEVOPS_ORG_URL", "https://dev.azure.com/electreefi")
AZURE_PROJECT = os.environ.get("AZURE_DEVOPS_PROJECT", "EVSP")
AZURE_PAT = os.environ.get("AZURE_DEVOPS_PAT", "")
ROBOT_DIR = r"D:\ElectreeFi\automation\RobotFramework"

@mcp.tool()
def get_azure_pipeline_runs(top: int = 5) -> str:
    """Queries Azure DevOps REST API for the most recent pipeline execution runs."""
    if not AZURE_PAT:
        return "AZURE_DEVOPS_PAT is not set. Please provide your Personal Access Token in environment variables."
    
    url = f"{AZURE_ORG_URL}/{AZURE_PROJECT}/_apis/pipelines?api-version=7.1"
    headers = {"Authorization": f"Basic {AZURE_PAT}"}
    try:
        resp = requests.get(url, auth=("", AZURE_PAT), timeout=15)
        if resp.status_code == 200:
            data = resp.json()
            pipelines = data.get("value", [])
            summary = [f"Found {len(pipelines)} pipelines in {AZURE_PROJECT}:"]
            for p in pipelines[:top]:
                summary.append(f"- ID: {p.get('id')} | Name: {p.get('name')} | URL: {p.get('url')}")
            return "\n".join(summary)
        return f"Azure DevOps API returned HTTP {resp.status_code}: {resp.text}"
    except Exception as e:
        return f"Error contacting Azure DevOps API: {str(e)}"

@mcp.tool()
def run_robot_framework_suite(client: str = "electreefi", suite_name: str = "smoke_tests.robot", headless: bool = True) -> str:
    """Executes a Robot Framework test suite directly on the local automation framework and returns the summary."""
    test_path = os.path.join(ROBOT_DIR, "tests", client, suite_name)
    if not os.path.exists(test_path):
        return f"Test suite file not found at: {test_path}"
    
    output_dir = os.path.join(r"D:\ElectreeFi\automation\results", "mcp_runs")
    os.makedirs(output_dir, exist_ok=True)
    
    python_exe = sys.executable
    cmd = [
        python_exe, "-m", "robot",
        "--variable", f"CLIENT:{client}",
        "--variable", f"HEADLESS:{str(headless).lower()}",
        "--outputdir", output_dir,
        test_path
    ]
    
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        status = "PASSED" if res.returncode == 0 else f"FAILED (code {res.returncode})"
        return f"Robot Framework Suite: {suite_name} completed with status: {status}\n\nConsole Tail:\n{res.stdout[-1500:]}"
    except Exception as e:
        return f"Execution error: {str(e)}"

@mcp.tool()
def check_staging_cluster_health() -> str:
    """Checks the live health and response time of the ElectreeFi Mahi-Staging cluster."""
    url = "https://ev.electreefi.com/Account/Login"
    try:
        resp = requests.get(url, timeout=10)
        return f"Staging cluster ({url}) is UP. HTTP Status: {resp.status_code}, Elapsed: {resp.elapsed.total_seconds():.2f}s"
    except Exception as e:
        return f"Staging cluster unreachable: {str(e)}"

if __name__ == "__main__":
    mcp.run()
