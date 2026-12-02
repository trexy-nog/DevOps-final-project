import os
import platform
import datetime
import time

def run_health_check():
    print("=" * 40)
    print("DEVOPS SYSTEM HEALTH CHECK")
    print("=" * 40)

    print("Operating System:", platform.system())
    print("Python Version:", platform.python_version())
    print("Current Directory:", os.getcwd())

    print("System Health: RUNNING SUCCESSFULLY")
    print("Check Time:", datetime.datetime.now())
    print("-" * 40)


if __name__ == "__main__":

    continuous = os.getenv("CONTINUOUS", "false").lower() == "true"

    if continuous:
        while True:
            run_health_check()
            time.sleep(30)
    else:
        run_health_check()