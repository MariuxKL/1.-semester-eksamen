#Ind: "Oct 21 08:15:19 b2b-server01 sshd[1904]: Failed password ... from 203.0.113.45 port ..."
#Ud: ("Oct 21 08:15:19", "203.0.113.45", "LOGIN_FAILED")


def parse_syslog_log(line):
    parts = line.split()   #Splitter ved ét eller flere mellemrum

    timestamp = parts[0] + " " + parts[1] + " " + parts[2]

    source_ip = "Ingen ip" #Hvis der ikke er nogen IP er source ip = ingenting
    for position, word in enumerate(parts):
        if word == "from":
            source_ip = parts[position + 1]   # ordet efter "from"
            break
            #Skal rettes til da index 23 indeholder "order" i ip-feltet
            
    event_type = "ANDET"
    if "Failed password" in line:
        event_type = "LOGIN_FAILED"
    if "Accepted" in line:
        event_type = "LOGIN_SUCCESS"

    return timestamp, source_ip, event_type
