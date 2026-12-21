"""Day 13 - Set 3: Attendance Report Generator."""

from dataclasses import dataclass
from datetime import date

class Learner:

    def __init__(self, learner_id, name):

        cleaned_id = learner_id.strip().upper()

        if not self.is_valid_id(cleaned_id):
            raise ValueError(
                "Learner ID must contain L followed by digits."
            )

        self.learner_id = cleaned_id

        self.name = " ".join(
            name.strip().split()
        ).title()

    def __eq__(self, other):

        if not isinstance(other, Learner):
            return NotImplemented

        return self.learner_id == other.learner_id

    def __hash__(self):

        return hash(self.learner_id)

    def __repr__(self):

        return (
            f"Learner(learner_id={self.learner_id!r}, "
            f"name={self.name!r})"
        )

    def __str__(self):

        return f"{self.learner_id} - {self.name}"

    @staticmethod
    def is_valid_id(learner_id):

        value = learner_id.strip().upper()

        return (
            len(value) > 1
            and value.startswith("L")
            and value[1:].isdigit()
        )

    @classmethod
    def from_dict(cls, data):

        try:
            return cls(
                data["learner_id"],
                data["name"]
            )

        except KeyError as error:

            raise ValueError(
                f"Missing learner field: {error.args[0]}"
            ) from error


class Course:

    def __init__(self, course_code, course_name):

        self.course_code = course_code.strip().upper()

        self.course_name = " ".join(
            course_name.strip().split()
        ).title()

    def __eq__(self, other):

        if not isinstance(other, Course):
            return NotImplemented

        return self.course_code == other.course_code

    def __hash__(self):

        return hash(self.course_code)

    def __repr__(self):

        return (
            f"Course(course_code={self.course_code!r}, "
            f"course_name={self.course_name!r})"
        )

    def __str__(self):

        return f"{self.course_code} - {self.course_name}"


@dataclass(frozen=True)
class AttendanceRecord:

    learner_id: str
    learner_name: str
    attendance_date: date
    status: str

    def __post_init__(self):

        object.__setattr__(
            self,
            "learner_id",
            self.learner_id.strip().upper()
        )

        object.__setattr__(
            self,
            "learner_name",
            " ".join(
                self.learner_name.strip().split()
            ).title()
        )

        object.__setattr__(
            self,
            "status",
            self.status.strip().upper()
        )

        if not Learner.is_valid_id(self.learner_id):
            raise ValueError("Invalid learner ID")

        if self.status not in {"P", "A"}:
            raise ValueError(
                "Attendance status must be P or A"
            )


def parse_attendance_line(line):

    parts = line.strip().split("|")

    if len(parts) != 4:

        raise ValueError(
            "Expected four fields: "
            "learner_id|name|YYYY-MM-DD|P/A"
        )

    learner_id, learner_name, date_text, status = (
        part.strip() for part in parts
    )

    if not Learner.is_valid_id(learner_id):

        raise ValueError(
            "Learner ID must look like L101"
        )

    if not learner_name:

        raise ValueError(
            "Learner name cannot be empty"
        )

    try:

        attendance_date = date.fromisoformat(date_text)

    except ValueError as error:

        raise ValueError(
            "Date must be in YYYY-MM-DD format"
        ) from error

    if status.upper() not in {"P", "A"}:

        raise ValueError(
            "Status must be P (Present) or A (Absent)"
        )

    return AttendanceRecord(
        learner_id,
        learner_name,
        attendance_date,
        status
    )


def create_report(records):

    title = "BATCH ATTENDANCE REPORT"

    width = 66

    output = [
        title.center(width),
        "=" * width
    ]

    header = (
        f"{'LEARNER ID':<13}"
        f"{'LEARNER NAME':<24}"
        f"{'DATE':<14}"
        f"{'STATUS':>8}"
    )

    output.append(header)
    output.append("-" * width)

    for record in records:

        status_text = (
            "Present"
            if record.status == "P"
            else "Absent"
        )

        output.append(
            f"{record.learner_id:<13}"
            f"{record.learner_name:<24}"
            f"{record.attendance_date:%Y-%m-%d}  "
            f"{status_text:>8}"
        )

    present_count = sum(
        1 for record in records
        if record.status == "P"
    )

    total_count = len(records)

    percentage = (
        present_count / total_count * 100
        if total_count
        else 0.0
    )

    output.extend([
        "-" * width,
        f"Present: {present_count}/{total_count}",
        f"Attendance percentage: {percentage:6.2f}%",
        "=" * width
    ])

    return "\n".join(output)


def main():

    print("ATTENDANCE REPORT GENERATOR")

    print("\n--- Learner Equality and Hashing ---")

    learner_one = Learner("l101", "Asha")

    learner_duplicate = Learner(
        "L101",
        "Asha Kumar"
    )

    learner_two = Learner("L102", "Ravi")

    learner_dictionary = {
        learner_one: "Batch A",
        learner_duplicate: "Batch B",
        learner_two: "Batch A"
    }

    print("Learner dictionary:", learner_dictionary)

    print(
        "L101 objects are equal:",
        learner_one == learner_duplicate
    )

    print(
        "Dictionary size:",
        len(learner_dictionary)
    )

    print("\n--- Course Equality and Hashing ---")

    python_course = Course(
        "py101",
        "python programming"
    )

    same_course = Course(
        "PY101",
        "Python basics"
    )

    sql_course = Course(
        "SQL201",
        "SQL fundamentals"
    )

    course_dictionary = {
        python_course: "Beginner",
        same_course: "Intermediate",
        sql_course: "Beginner"
    }

    print("Course dictionary:", course_dictionary)

    print(
        "PY101 objects are equal:",
        python_course == same_course
    )

    print(
        "Dictionary size:",
        len(course_dictionary)
    )

    print("\n--- Attendance Line Validation ---")

    source_lines = [
        "L101|Asha|2024-03-01|P",
        "L102|Ravi|2024-03-01|A",
        "L103|Meena|2024-03-01|P",
        "bad-line-without-four-fields",
        "L10X|Kiran|2024-03-01|P",
        "L104|Nila|2024-02-30|P",
        "L105|Arun|2024-03-01|X"
    ]

    valid_records = []

    for line in source_lines:

        try:

            record = parse_attendance_line(line)

            valid_records.append(record)

            print("VALID:", record)

        except ValueError as error:

            print(
                "MALFORMED:",
                repr(line),
                "->",
                error
            )

    print("\n--- Attendance Report ---")

    print(create_report(valid_records))

    print("\n--- Frozen AttendanceRecord ---")

    sample = valid_records[0]

    print("Before modification:", sample)

    try:

        sample.status = "A"

    except (AttributeError, TypeError) as error:

        print(
            "Modification blocked:",
            type(error).__name__,
            "-",
            error
        )

    print("\n--- Static Method ---")

    print(
        "L101 valid?",
        Learner.is_valid_id("L101")
    )

    print(
        "ABC invalid?",
        Learner.is_valid_id("ABC")
    )

    print("\n--- Class Method ---")

    learner_from_dictionary = Learner.from_dict({
        "learner_id": "L110",
        "name": "  diya  sharma "
    })

    print(
        "Created from dictionary:",
        learner_from_dictionary
    )

    print(
        "Representation:",
        repr(learner_from_dictionary)
    )


if __name__ == "__main__":
    main()
