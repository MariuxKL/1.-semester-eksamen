#Import fra diverse libraries
from pathlib import Path
from tabulate import tabulate

#Import fra andre python filer
from log_format_detection import detect_log_format
from parse_api import parse_api_log
from parse_syslog import parse_syslog_log

file_path=input("Indtast den absolutte fil sti: ").strip()

if Path(file_path).is_file():
    api_rows=[]
    linux_syslog_rows=[]

    with open(file_path, "r", encoding="utf-8") as file:
        for number, line in enumerate(file): #enumerate() pakker hver linje sammen med en tæller, som starter ved 0

            log_type = detect_log_format(line)
            if log_type == "b2b_api":
                timestamp, source_ip, event_type = parse_api_log(line)
                api_rows.append((number, timestamp, source_ip, event_type))

            elif log_type == "linux_syslog":
                timestamp, source_ip, event_type = parse_syslog_log(line)
                linux_syslog_rows.append((number, timestamp, source_ip, event_type))
    print(tabulate(api_rows,
                   headers=["Linje", "Tid", "IP", "Hændelse"],
                   tablefmt="grid"))
    print(tabulate(linux_syslog_rows,
                       headers=["Linje", "Tid", "IP", "Hændelse"],
                       tablefmt="grid"))
else:
    print("Filen eksisterer ikke")


#C:\Users\mariu\Downloads\cyb.1Semester.eksamen-main\cyb.1Semester.eksamen-main\logs\b2b_api.log