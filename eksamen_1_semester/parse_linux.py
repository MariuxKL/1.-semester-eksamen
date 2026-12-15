def parse_linux_log(line):
    parts = line.split() #Splitter ved et eller flere mellemrum
    
    if len(parts) >= 5:
        timestamp = parts[0] + " " + parts[1] + " " + parts[2]
        host = parts[3]
        proces_pid = parts[4]
    else:
        return None
    
    event_types = []
    if "Failed password" in line:
        event_types.append("Mislykkede SSH-login")
    if "invalid user" in line.lower(): #Bruger lower fordi der står invalid user både med stort I og lille i, i log
        event_types.append("Loginforsøg med ukendte brugere")
    if "sudo" in line and "authentication failure" in line:
        event_types.append("Mislykkede sudo-autentificeringer")
    if not event_types:
        event_types.append("Andet")
    return timestamp, host, proces_pid, event_types
