import re

# Kun til identifikation: vi gemmer ikke noget (ingen grupper).
# r"..." = raw string, så \d og \s ikke fortolkes af Python selv.
SERVERLOG = re.compile(
    r"^[A-Z][a-z]{2}\s+\d{1,2}\s\d{2}:\d{2}:\d{2}" 
)

API = re.compile(
    r"^timestamp=\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}" #ISO 8601-tidsstempel/format
)

def detect_log_format(log_line: str) -> str:
    """Returnerer 'linux_syslog', 'b2b_api' eller 'unknown'."""
    line = log_line.strip()  #fjerner \n, så $ og ^ opfører sig forudsigeligt

    #match() tjekker kun fra linjens start, hvilket er det, vi vil have her
    if SERVERLOG.match(line):
        return "linux_syslog"
    if API.match(line):
        return "b2b_api"

    #Ukendt format returneres eksplicit i stedet for at blive ignoreret stille
    return "unknown"