#Import fra diverse libraries
from pathlib import Path
from tabulate import tabulate
import sqlite3

#Import fra andre python filer
from log_format_detection import detect_log_format
from parse_api import parse_api_log
from parse_linux import parse_linux_log

#Oprettelse af database mappe/fil og connnection til sqlite
project = Path.cwd()

database_folder = project / "database"
database_folder.mkdir(exist_ok=True)

database_file = database_folder / "logdata.db"

connection = sqlite3.connect(database_file)

#Oprettelse af sqlite tabeller
connection.execute("""
    CREATE TABLE IF NOT EXISTS api_log (
         event_id INTEGER PRIMARY KEY, number INTEGER, timestamp TEXT, client_id TEXT, 
         source_ip TEXT, event_type TEXT, request_id TEXT, order_id TEXT, 
         product_id TEXT, quantity TEXT, auth_status TEXT, result TEXT
    )
""")

connection.execute("""
    CREATE TABLE IF NOT EXISTS linux_server_log(
        event_id INTEGER PRIMARY KEY, 
        number INTEGER, timestamp TEXT, host TEXT, proces_pid TEXT, event_types TEXT
    )
""")

#Indlæsning af filsti og behandling af logfilen
file_path=input("Indtast den absolutte fil sti: ").strip()

if Path(file_path).is_file():
    api_rows=[]
    linux_server_rows=[]

    Authentication_failed = 0
    Authorization_failed = 0
    Rate_limit_exceeded = 0

    Mislykkede_SSH_login = 0
    Loginforsøg_med_ukendte_brugere = 0
    Mislykkede_sudo_autentificeringer = 0
    Ugyldige_linjer = 0

    with open(file_path, "r", encoding="utf-8") as file:
        for number, line in enumerate(file): #enumerate() pakker hver linje sammen med en tæller, som starter ved 0

            log_type = detect_log_format(line)
            if log_type == "b2b_api":
                timestamp, client_id, source_ip, event_type, request_id, order_id, product_id, quantity, auth_status, result = parse_api_log(line)
                api_rows.append((number, timestamp, client_id, source_ip, event_type, request_id, order_id, product_id, quantity, auth_status, result))

                if result == "AUTHENTICATION_FAILED":
                    Authentication_failed = Authentication_failed + 1
                if result == "AUTHORIZATION_FAILED":
                    Authorization_failed = Authorization_failed + 1
                if result == "RATE_LIMIT_EXCEEDED":
                    Rate_limit_exceeded = Rate_limit_exceeded + 1

            elif log_type == "linux_server":
                parsed = parse_linux_log(line)
                if  parsed is None:
                    Ugyldige_linjer = Ugyldige_linjer + 1

                else:
                    timestamp, host, proces_pid, event_types = parse_linux_log(line)
                    linux_server_rows.append((number, timestamp, host, proces_pid, str(event_types)))

                    if "Mislykkede SSH-login" in event_types:
                        Mislykkede_SSH_login = Mislykkede_SSH_login + 1
                    if "Loginforsøg med ukendte brugere" in event_types:
                        Loginforsøg_med_ukendte_brugere = Loginforsøg_med_ukendte_brugere + 1
                    if "Mislykkede sudo-autentificeringer" in event_types:
                        Mislykkede_sudo_autentificeringer = Mislykkede_sudo_autentificeringer + 1

#INSERT ind i sqlite tabellerne
    if len(api_rows) > 0:
        connection.execute("DELETE FROM api_log")
        for row in api_rows:
            connection.execute(
                """
            INSERT INTO api_log
                (number, timestamp, client_id, source_ip, event_type, request_id, order_id, product_id, quantity, auth_status, result)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            row
            )
    if len(linux_server_rows) > 0:
        connection.execute("DELETE FROM linux_server_log")
        for row in linux_server_rows:
            connection.execute(
            """
            INSERT INTO linux_server_log
                (number, timestamp, host, proces_pid, event_types)
            VALUES (?, ?, ?, ?, ?)
            """,
            row
            )
#Commit og lukning af sqlite databasen
    connection.commit()

#Print af tabulate og visning af mængden af sikkerhedshændelser baseret på krav fra casen
    if len(api_rows) > 0:
        print(tabulate(api_rows,
            headers=["Linje", "Tid", "Klient", "IP", "Hændelse","Request", "Ordre", 
                    "Produkt", "Kvantitet", "Authentication", "Resultat af auth"],
            tablefmt="grid"))
        print("Authentication_failed: ", Authentication_failed)
        print("Authorization_failed: ", Authorization_failed)
        print("Rate_limit_exceeded: ", Rate_limit_exceeded)

    if len(linux_server_rows) > 0:
        print(tabulate(linux_server_rows,
            headers=["Linje", "Tid", "Host", "Proces", "Hændelse"],
            tablefmt="grid"))
        print("Mislykkede_SSH_login: ", Mislykkede_SSH_login)
        print("Loginforsøg_med_ukendte_brugere: ", Loginforsøg_med_ukendte_brugere)
        print("Mislykkede_sudo_autentificeringer: ", Mislykkede_sudo_autentificeringer)
        print("Ugyldige_linjer: ", Ugyldige_linjer)

else:
    print("Filen eksisterer ikke")

connection.close()
