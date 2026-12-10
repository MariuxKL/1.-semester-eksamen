#Import fra diverse libraries
from datetime import datetime #Importer datetime, så python kan hente dages dato
from pathlib import Path
from tabulate import tabulate

#Import fra andre python filer
from log_format_detection import detect_log_format
from parse_api import parse_api_log
from parse_syslog import parse_syslog_log

HEADERS = ["Linje", "Tid", "IP", "Hændelse"]
#Gemmer headers i en list, samlet et sted så de ikke skrives to gange, først for b2b_api og derefter linux_syslog


def write_log_report(log_type: str, rows: list, run_date: str) -> None: 
#opretter en ny funktion write_log_report
#log_type, rows og run_date er de informationer funktionen sender med ind
#-> None, betyder at funktionen ikke sender en værdi tilbage
    table_output = tabulate(rows, headers=HEADERS, tablefmt="grid")
    #Opretter selve tabelen som der ser ud
    print(table_output)
    #Printer tabelen i terminalen

    output_path = Path(f"{log_type}-{run_date}.txt")
    #opretter selve .txt filen, hvor alt inde i f-strengen aka alt inde i {} bliver skiftet ud med de rigtige dataer
    #Så log_type bliver laver om til enten b2b_api eller linux_syslog og run_date laves om til dateon filen blev oprettet på
    output_path.write_text(table_output + "\n", encoding="utf-8")
    #Her skrives hele tabelen skrevet ind i den opretted .txt fil. Utf-8 bruges så å-æ-ø godt kan gemmes uden det bliver laver om til special tegn


file_path = input("Indtast den absolutte fil sti: ").strip()

if Path(file_path).is_file():
    api_rows = []
    linux_syslog_rows = []

    with open(file_path, "r", encoding="utf-8") as file:
        # enumerate() pakker hver linje sammen med en tæller, som starter ved 0
        for number, line in enumerate(file):
            log_type = detect_log_format(line)
            if log_type == "b2b_api":
                timestamp, source_ip, event_type = parse_api_log(line)
                api_rows.append((number, timestamp, source_ip, event_type))

            elif log_type == "linux_syslog":
                timestamp, source_ip, event_type = parse_syslog_log(line)
                linux_syslog_rows.append((number, timestamp, source_ip, event_type))

    run_date = datetime.now().strftime("%d-%m-%Y") #Her henter python dages dato med dag-måned-år
    if api_rows:
        write_log_report("b2b_api", api_rows, run_date)
    if linux_syslog_rows:
        write_log_report("linux_syslog", linux_syslog_rows, run_date)
    #Her bruger vi et if til at tjekke hvilken type log fil der er i brug, så det kun er den der bliver udskrevet.
    #Før hen fik vi begge tabeler udskrevet, dog hvor bare en af dem hvar tom.
else:
    print("Filen eksisterer ikke")


#C:\Users\mariu\Downloads\cyb.1Semester.eksamen-main\cyb.1Semester.eksamen-main\logs\b2b_api.log