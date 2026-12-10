def parse_api_log(line):
    #Første split: deler hele linjen ved hver "|"
    #Det bliver til:
    #['timestamp=2026-10-21T08:05:40', 'client_id=C1001', 'source_ip=198.51.100.21', 'action=CREATE_ORDER']
    parts = line.split("|")

    timestamp = ""
    source_ip = ""
    event_type = ""

    for part in parts:
        #Andet split: deler ét stykke ved "=" og pakker de to dele ud i key og value
        #For eksempel: "source_ip=198.51.100.21".split("=") bliver til ['source_ip', '198.51.100.21']
        key, value = part.split("=")
        if key == "timestamp":
            timestamp = value
        if key == "source_ip":
            source_ip = value
        if key == "action":
            event_type = value
        if "=" not in part:
            continue#Hvis der ikke er et = så springer koden det over og fortsætter.
                    #Så undgår vi error

    return timestamp, source_ip, event_type