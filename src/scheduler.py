import schedule
import time
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from main import run_pipeline

def job():
    print("Running pipeline...")
    run_pipeline()

job()

schedule.every(10).seconds.do(job)

print("Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(1)