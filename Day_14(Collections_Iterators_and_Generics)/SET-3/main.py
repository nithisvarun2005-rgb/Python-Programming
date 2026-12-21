"""Day 14 - Set 3: Course Waitlist"""
from functools import total_ordering

@total_ordering
class Learner:

    def __init__(
        self,
        learner_id,
        name,
        course,
        score,
        registration_order,
        completed_courses
    ):

        self.learner_id = learner_id
        self.name = name
        self.course = course
        self.score = score
        self.registration_order = registration_order
        self.completed_courses = set(completed_courses)

    def __eq__(self, other):

        if not isinstance(other, Learner):
            return NotImplemented

        return (
            self.learner_id == other.learner_id
            and self.course == other.course
        )

    def __lt__(self, other):

        if not isinstance(other, Learner):
            return NotImplemented

        return (
            self.course,
            -self.score,
            self.name.casefold(),
            self.learner_id
        ) < (
            other.course,
            -other.score,
            other.name.casefold(),
            other.learner_id
        )

    def __hash__(self):

        return hash((self.learner_id, self.course))

    def __str__(self):

        return (
            f"{self.learner_id} | {self.name} | "
            f"{self.course} | Score: {self.score} | "
            f"Registration: {self.registration_order}"
        )

    def __repr__(self):

        return (
            f"Learner({self.learner_id!r}, "
            f"{self.name!r}, {self.course!r}, "
            f"{self.score!r})"
        )


def remove_duplicate_registrations(learners):

    unique_learners = []
    seen = set()

    for learner in learners:

        if learner not in seen:

            seen.add(learner)
            unique_learners.append(learner)

    removed = len(learners) - len(unique_learners)

    return unique_learners, removed


def sort_with_key(learners):

    return sorted(
        learners,
        key=lambda learner: (
            learner.course,
            -learner.score,
            learner.name.casefold()
        )
    )


def sort_with_total_ordering(learners):

    return sorted(learners)


def batch_generator(learners, batch_size):

    if batch_size <= 0:
        raise ValueError("Batch size must be greater than zero")

    for start in range(0, len(learners), batch_size):

        yield learners[start:start + batch_size]


def check_eligibility(learner, mandatory_courses):

    completed = learner.completed_courses

    missing = mandatory_courses - completed

    eligible = mandatory_courses.issubset(completed)

    return eligible, missing


def main():

    print("=" * 65)
    print("COURSE WAITLIST MANAGEMENT")
    print("=" * 65)


    mandatory_courses = frozenset({
        "Python Basics",
        "Programming Fundamentals"
    })

    print("\n--- 1. Mandatory Prerequisites ---")

    print("Prerequisites:", mandatory_courses)

    learners = [

        Learner(
            "L101", "Asha", "Python Advanced",
            92, 1,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L102", "Ravi", "Java Advanced",
            85, 2,
            {"Programming Fundamentals"}
        ),

        Learner(
            "L103", "Meena", "Python Advanced",
            88, 3,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L104", "Kiran", "Java Advanced",
            95, 4,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L105", "Diya", "Python Advanced",
            88, 5,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L106", "Arun", "Data Science",
            90, 6,
            {"Python Basics"}
        ),

        Learner(
            "L107", "Nila", "Java Advanced",
            91, 7,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L108", "Vijay", "Data Science",
            82, 8,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L109", "Priya", "Python Advanced",
            95, 9,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L110", "Surya", "Data Science",
            87, 10,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L101", "Asha", "Python Advanced",
            92, 11,
            {"Python Basics", "Programming Fundamentals"}
        ),

        Learner(
            "L103", "Meena", "Python Advanced",
            88, 12,
            {"Python Basics", "Programming Fundamentals"}
        )
    ]


    print("\n--- 2. Original Registrations ---")

    print("Total registrations:", len(learners))

    for learner in learners:
        print(learner)

    print("\n--- 3. Duplicate Removal Using Set ---")

    unique_learners, removed = remove_duplicate_registrations(
        learners
    )

    print("Original registrations:", len(learners))
    print("Unique registrations:", len(unique_learners))
    print("Duplicates removed:", removed)

    for learner in unique_learners:
        print(learner)


    print("\n--- 4. First-Come-First-Served Waitlist ---")

    waitlist = sorted(
        unique_learners,
        key=lambda learner: learner.registration_order
    )

    for position, learner in enumerate(waitlist, start=1):

        print(
            f"Position {position}: "
            f"{learner.name} - {learner.course}"
        )

    print("\n--- 5. Final Roster Using Key Function ---")

    key_sorted = sort_with_key(unique_learners)

    for learner in key_sorted:
        print(learner)

    print("\n--- 6. Final Roster Using Total Ordering ---")

    comparator_sorted = sort_with_total_ordering(
        unique_learners
    )

    for learner in comparator_sorted:
        print(learner)

    print(
        "\nBoth sorting approaches produce the same order:",
        key_sorted == comparator_sorted
    )


    print("\n--- 7. Generator-Based Batch Iterator ---")

    batch_number = 1

    for batch in batch_generator(key_sorted, 3):

        print(f"\nBatch {batch_number}:")

        for learner in batch:
            print(learner)

        batch_number += 1

    print("\n--- 8. Eligibility Checking ---")

    for learner in unique_learners:

        eligible, missing = check_eligibility(
            learner,
            mandatory_courses
        )

        print(f"\nLearner: {learner.name}")

        print("Eligible:", eligible)

        if eligible:

            print("All mandatory prerequisites completed.")

        else:

            print("Missing prerequisites:", missing)

    print("\n--- 9. Frozenset and Set Operations ---")

    sample_learner = unique_learners[0]

    completed = sample_learner.completed_courses

    print("Mandatory courses:", mandatory_courses)

    print("Completed courses:", completed)

    print(
        "Missing courses:",
        mandatory_courses - completed
    )

    print(
        "Common courses:",
        mandatory_courses & completed
    )

    print(
        "All completed courses:",
        mandatory_courses | completed
    )

    print("\nAssignment completed successfully.")


if __name__ == "__main__":
    main()

