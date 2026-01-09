import time

class Metrics:
    def __init__(self):
        self.start_time = time.time()
        self.test_cases = 0
        self.passed = 0
        self.failed = 0
        self.flights_extracted = 0

    def record_test(self, status, flights):
        self.test_cases += 1
        if status:
            self.passed += 1
        else:
            self.failed += 1
        self.flights_extracted += flights

    def report(self):
        duration = time.time() - self.start_time
        return {
            "Total Tests": self.test_cases,
            "Passed": self.passed,
            "Failed": self.failed,
            "Flights Extracted": self.flights_extracted,
            "Execution Time (sec)": round(duration, 2)
        }
