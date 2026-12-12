#Import fra diverse libraries
from pathlib import Path
from tabulate import tabulate

#Import fra andre python filer
from log_format_detection import detect_log_format
from parse_api import parse_api_log
from parse_linux import parse_linux_log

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
                timestamp, host, proces_pid, event_types = parse_linux_log(line)
                linux_server_rows.append((number, timestamp, host, proces_pid, str(event_types)))

                if "Mislykkede SSH-login" in event_types:
                    Mislykkede_SSH_login = Mislykkede_SSH_login + 1
                if "Loginforsøg med ukendte brugere" in event_types:
                    Loginforsøg_med_ukendte_brugere = Loginforsøg_med_ukendte_brugere + 1
                if "Mislykkede sudo-autentificeringer" in event_types:
                    Mislykkede_sudo_autentificeringer = Mislykkede_sudo_autentificeringer + 1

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

else:
    print("Filen eksisterer ikke")


#C:\Users\mariu\Downloads\cyb.1Semester.eksamen-main\cyb.1Semester.eksamen-main\logs\b2b_api.log
#C:\Users\mariu\Downloads\cyb.1Semester.eksamen-main\cyb.1Semester.eksamen-main\logs\linux_server.log