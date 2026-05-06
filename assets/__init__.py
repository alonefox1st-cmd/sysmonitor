import os
import json

def log(data="", newline=True):
    path = os.path.join(os.path.abspath("."), "debug", "logs.log")
    if data in ["$debug.clear-file", "$debug.clear-log"]:
            with open(mode="w", file=path, encoding="utf-8") as logfile:
                logfile.write("")
    elif data in ["$debug"]:
        debug_help=""""Debug help:
                   to clear the log file use $debug.clear-file or $debug.clear-log
        """
        print(debug_help)
    else:
        if newline==True:
            with open(mode="a", file=path, encoding="utf-8") as logfile:
                logfile.write(data + "\n")
        elif newline==False:
            with open(mode="a", file=path, encoding="utf-8") as logfile:
                logfile.write("{SOL}" + data + "{EOL}")
        
def Log(data="", newline=True):
    log(data=data, newline=newline)

def config(action="read", data=""):
    path = os.path.join(os.path.abspath("."), "debug", "config.json")
    action = action.lower()

    if action in ["read", "r", "get"]:
        with open(path, "r", encoding="utf-8") as configfile:
            cfg = json.load(configfile)
            if not data:
                return cfg
            if data == "devmode":
                data = "dev-mode"
            return cfg.get(data)
    elif action in ["write", "w"]:
        if data is None:
            raise ValueError("You must provide data to write to config.json")

        with open(path, "w", encoding="utf-8") as configfile:
            json.dump(data, configfile, indent=4)
            return True
    else:
        raise ValueError("Invalid action. Use 'read'/'r' or 'write'/'w'.")
