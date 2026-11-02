from time import sleep
from datetime import datetime

while True:
    print(datetime.now().strftime("%H:%M:%S"))
    sleep(1)
