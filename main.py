from anthropics_examples.sync_call import TICKETS, classify_sync
import time
from dotenv import load_dotenv
load_dotenv()  # Must run BEFORE importing your other module

class Main:
    def run(self):
        print("called main file")
        start = time.perf_counter()
        # for ticket in TICKETS:
        #     answers = classify_sync(ticket)
        #     print(answers, f"{time.perf_counter() - start:.1f}s")

if __name__ == "__main__":
    Main().run()