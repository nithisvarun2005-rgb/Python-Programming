from datetime import datetime
from itertools import groupby, chain, islice
from collections import defaultdict
from functools import reduce
import tracemalloc
import time


# 1. GENERATOR TO READ LOG FILE LAZILY

def read_log_file(filename):

    with open(filename, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            try:
                parts = [part.strip() for part in line.split("|")]

                if len(parts) != 5:
                    raise ValueError("Incorrect number of fields")

                timestamp = datetime.strptime(
                    parts[0], "%Y-%m-%d %H:%M:%S"
                )

                if not parts[1] or not parts[2]:
                    raise ValueError("Missing log level or service")

                response_time = int(parts[3])

                if response_time < 0:
                    raise ValueError("Negative response time")

                record = {
                    "timestamp": timestamp,
                    "hour": timestamp.strftime("%Y-%m-%d %H:00"),
                    "level": parts[1].upper(),
                    "service": parts[2],
                    "response_time": response_time,
                    "message": parts[4],
                    "valid": True
                }

                yield record

            except ValueError as error:

                yield {
                    "valid": False,
                    "line_number": line_number,
                    "message": str(error)
                }


# 2. LOAD VALID RECORDS AND REPORT MALFORMED LINES

def process_logs(filename):

    valid_records = []
    malformed_records = []

    for record in read_log_file(filename):

        if record["valid"]:
            valid_records.append(record)
        else:
            malformed_records.append(record)

    return valid_records, malformed_records


# 3. ERROR COUNT PER HOUR USING GROUPBY

def error_count_per_hour(records):

    error_records = [
        record for record in records
        if record["level"] == "ERROR"
    ]

    sorted_errors = sorted(
        error_records,
        key=lambda record: record["hour"]
    )

    hourly_counts = {}

    for hour, group in groupby(
        sorted_errors,
        key=lambda record: record["hour"]
    ):

        hourly_counts[hour] = sum(
            1 for record in group
        )

    return hourly_counts


# 4. FIRST 10 ERRORS USING CHAIN AND ISLICE

def first_ten_errors(records):

    error_records = (
        record for record in records
        if record["level"] == "ERROR"
    )

    critical_records = (
        record for record in records
        if record["level"] == "CRITICAL"
    )

    combined_errors = chain(
        error_records,
        critical_records
    )

    return list(islice(combined_errors, 10))

---
# 5. GROUP ERRORS BY SERVICE
# USING DEFAULTDICT(LIST)

def group_errors_by_service(records):

    service_errors = defaultdict(list)

    for record in records:

        if record["level"] in ("ERROR", "CRITICAL"):

            service_errors[record["service"]].append(
                record
            )

    return service_errors

# 6. AVERAGE RESPONSE TIME PER SERVICE
# USING DICTIONARY COMPREHENSION

def average_response_time(records):

    service_names = {
        record["service"] for record in records
    }

    averages = {
        service: round(
            sum(
                record["response_time"]
                for record in records
                if record["service"] == service
            ) / sum(
                1 for record in records
                if record["service"] == service
            ),
            2
        )
        for service in service_names
    }

    return averages


# 7. MAXIMUM RESPONSE TIME USING REDUCE

def maximum_response_time(records):

    response_times = [
        record["response_time"]
        for record in records
    ]

    if not response_times:
        return 0

    reduce_maximum = reduce(
        lambda first, second:
        first if first > second else second,
        response_times
    )

    builtin_maximum = max(response_times)

    print("Maximum using reduce():", reduce_maximum)
    print("Maximum using max():", builtin_maximum)

    return reduce_maximum


# 8. COMPREHENSION VS EXPLICIT LOOP
# FOR 100,000 RECORDS

def compare_processing_methods():

    print("\n--- 100,000 RECORD PERFORMANCE COMPARISON ---")

    sample_lines = [
        f"2026-12-21 09:00:00 | INFO | ServiceA | {i % 1000} | Sample"
        for i in range(100000)
    ]


    tracemalloc.start()
    start_time = time.perf_counter()

    comprehension_result = [
        int(line.split("|")[3].strip())
        for line in sample_lines
    ]

    comprehension_time = time.perf_counter() - start_time

    _, comprehension_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tracemalloc.start()
    start_time = time.perf_counter()

    loop_result = []

    for line in sample_lines:
        response_time = int(line.split("|")[3].strip())
        loop_result.append(response_time)

    loop_time = time.perf_counter() - start_time

    _, loop_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print("Records processed:", len(sample_lines))

    print("\nComprehension Approach:")
    print("Execution time:", round(comprehension_time, 4), "seconds")
    print("Peak memory:", round(comprehension_memory / 1024, 2), "KB")

    print("\nExplicit Loop Approach:")
    print("Execution time:", round(loop_time, 4), "seconds")
    print("Peak memory:", round(loop_memory / 1024, 2), "KB")

    print("\nResults are equal:", comprehension_result == loop_result)


# 9. MAIN FUNCTION

def main():

    print("=" * 65)
    print("SERVER LOG ANALYTICS")
    print("=" * 65)

    valid_records, malformed_records = process_logs(
        "application.log"
    )

    print("\n--- 1. LOG PROCESSING SUMMARY ---")

    print("Total valid records:", len(valid_records))
    print("Malformed records:", len(malformed_records))

    for record in malformed_records:
        print(
            "Line", record["line_number"],
            ":", record["message"]
        )

    print("\n--- 2. ERROR COUNT PER HOUR ---")

    hourly_counts = error_count_per_hour(valid_records)

    for hour, count in hourly_counts.items():
        print(hour, "->", count, "errors")

    print("\n--- 3. FIRST 10 ERRORS ---")

    errors = first_ten_errors(valid_records)

    for record in errors:
        print(
            record["timestamp"],
            "|", record["service"],
            "|", record["message"]
        )

    print("\n--- 4. ERRORS GROUPED BY SERVICE ---")

    service_errors = group_errors_by_service(valid_records)

    for service, errors in service_errors.items():
        print(service, "->", len(errors), "errors")

    print("\n--- 5. AVERAGE RESPONSE TIME PER SERVICE ---")

    averages = average_response_time(valid_records)

    for service, average in averages.items():
        print(service, "->", average, "ms")

    print("\n--- 6. MAXIMUM RESPONSE TIME ---")

    maximum_response_time(valid_records)

    print("\n--- 7. PERFORMANCE COMPARISON ---")

    compare_processing_methods()

    print("\nServer log analytics completed successfully.")


if __name__ == "__main__":
    main()

