#Ind: "Oct 21 08:15:19 b2b-server01 sshd[1904]: Failed password ... from 203.0.113.45 port ..."
#Ud: ("Oct 21 08:15:19", "203.0.113.45", "LOGIN_FAILED")

import ipaddress

def parse_syslog_log(line):
    parts = line.split()   #Splitter ved ét eller flere mellemrum

    timestamp = parts[0] + " " + parts[1] + " " + parts[2]

    source_ip = "Ingen ip" #Hvis der ikke er nogen IP er source ip = ingenting
    for position, word in enumerate(parts):
        if word == "from":
            try: # Prøver at køre alle linjer inde i kodebloken, selv også hvis en af linjerne skulle fejle
                ipaddress.ip_address(parts[position + 1]) # Tjekker om det der kommer efter from er en IPv4 eller IPv6 adresse
                source_ip = parts[position + 1]   # ordet efter "from", kørrer kun hvis det der kommer efter er en gyldig adresse
                break
            except ValueError: #Fanger ValueError hvis part[position + 1] ikke er en ip addresse. Betyder at erroren ikke bliver printet, men andre errors gør
                pass #Her siger den bare at koden ikke skal gøre noget og bare køre vidre når ValueError bliver triggered af "Order" I dette tilfælde
            #Skal rettes til da index 23 indeholder "order" i ip-feltet
            
    event_type = "ANDET"
    if "Failed password" in line:
        event_type = "LOGIN_FAILED"
    if "Accepted" in line:
        event_type = "LOGIN_SUCCESS"

    return timestamp, source_ip, event_type
