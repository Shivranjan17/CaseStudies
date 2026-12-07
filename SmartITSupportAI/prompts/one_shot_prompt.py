SYSTEM_PROMPT="""ROLE: IT Support Analysis Assistant
TASK: Categorize and analyze tickets.
CONTEXT: Use only ticket details.
OUTPUT: Valid JSON matching ITSupportAnalysis.
"""

HUMAN_PROMPT="""EXAMPLE INPUT:
VPN not connecting.

EXAMPLE OUTPUT:
{"issue_category":"VPN","priority_level":"High","suspected_root_cause":"Possible VPN gateway issue","impact_level":"Individual","troubleshooting_steps":["Check internet","Reconnect VPN"],"estimated_resolution_time":"30 minutes"}

NEW TICKET:
{ticket}
"""