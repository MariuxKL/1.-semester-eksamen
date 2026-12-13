def parse_api_log(line):
    #Første split: deler hele linjen ved hver "|"
    #Det bliver til:
    #['timestamp=2026-10-21T08:05:40', 'client_id=C1001', 'source_ip=198.51.100.21', 'action=CREATE_ORDER']
    parts = line.split("|")

    timestamp = ""
    client_id = ""
    source_ip = ""
    event_type = ""
    request_id = ""
    order_id = ""
    product_id = ""
    quantity = ""
    auth_status = ""
    result = ""

    for part in parts:
        if "=" not in part:#Hvis der ikke er et = så springer koden det over og fortsætter.
            continue #Så undgår vi error
        #Andet split: deler ét stykke ved "=" og pakker de to dele ud i key og value
        #For eksempel: "source_ip=198.51.100.21".split("=") bliver til ['source_ip', '198.51.100.21']
        key, value = part.split("=")
        if key == "timestamp":
            timestamp = value
        if key == "client_id":
            client_id = value
        if key == "source_ip":
            source_ip = value
        if key == "action":
            event_type = value
        if key == "request_id":
            request_id = value
        if key == "order_id":
            order_id = value
        if key == "product_id":
            product_id = value
        if key == "quantity":
            quantity = value
        if key == "auth_status":
            auth_status = value
        if key == "result":
            result = value


    return timestamp, client_id, source_ip, event_type, request_id, order_id, product_id, quantity, auth_status, result 