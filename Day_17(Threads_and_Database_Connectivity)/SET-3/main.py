from concurrent.futures import ThreadPoolExecutor, as_completed

from dao.learner_dao import LearnerDAO
from repository.feedback_repository import FeedbackRepository


learner_dao = LearnerDAO()
feedback_repository = FeedbackRepository()


# 1. DISPLAY LEARNERS
def display_learners():

    learners = learner_dao.get_all_learners()

    print("\n========== LEARNER DETAILS ==========")

    for learner in learners:
        print(learner)


# 2. ADD LEARNER
def add_learner():

    learner_id = int(input("Enter learner ID: "))
    name = input("Enter learner name: ")
    email = input("Enter email: ")

    learner_dao.add_learner(
        learner_id, name, email
    )


# 3. DISPLAY LEARNER PROGRESS
def display_progress():

    learner_id = int(input("Enter learner ID: "))

    records = learner_dao.get_learner_progress(learner_id)

    print("\n========== LEARNER PROGRESS ==========")

    if records:
        for record in records:
            print(record)
    else:
        print("No progress records found.")


# 4. UPDATE PROGRESS
def update_progress():

    enrolment_id = int(input("Enter enrolment ID: "))
    completion = float(input("Enter completion percentage: "))

    learner_dao.update_progress(
        enrolment_id, completion
    )


# 5. ADD FEEDBACK
def add_feedback():

    feedback_id = int(input("Enter feedback ID: "))
    learner_id = int(input("Enter learner ID: "))
    course_name = input("Enter course name: ")
    rating = int(input("Enter rating (1-5): "))
    comments = input("Enter comments: ")

    feedback_repository.add_feedback(
        feedback_id,
        learner_id,
        course_name,
        rating,
        comments
    )

    feedback_repository.log_activity(
        learner_id,
        "Feedback submitted",
        "SUCCESS"
    )


# 6. DISPLAY ALL FEEDBACK
def display_feedback():

    records = feedback_repository.get_all_feedback()

    print("\n========== LEARNER FEEDBACK ==========")

    if records:
        for record in records:
            print(record)
    else:
        print("No feedback found.")


# 7. UPDATE FEEDBACK
def update_feedback():

    feedback_id = int(input("Enter feedback ID: "))
    rating = int(input("Enter new rating: "))
    comments = input("Enter new comments: ")

    feedback_repository.update_feedback(
        feedback_id, rating, comments
    )


# 8. DELETE FEEDBACK
def delete_feedback():

    feedback_id = int(input("Enter feedback ID: "))

    feedback_repository.delete_feedback(feedback_id)


# 9. FILTER FEEDBACK BY RATING
def filter_feedback():

    rating = int(input("Enter rating to filter: "))

    records = feedback_repository.filter_feedback_by_rating(
        rating
    )

    print("\n========== FILTERED FEEDBACK ==========")

    for record in records:
        print(record)

    if not records:
        print("No matching feedback found.")


# 10. DISPLAY FEEDBACK USING PROJECTION
def display_projection():

    records = feedback_repository.get_feedback_projection()

    print("\n========== FEEDBACK PROJECTION ==========")

    for record in records:
        print(record)


# 11. DISPLAY ACTIVITY LOGS
def display_activity_logs():

    learner_id = int(input("Enter learner ID: "))

    records = feedback_repository.get_activity_logs(
        learner_id
    )

    print("\n========== ACTIVITY LOGS ==========")

    for record in records:
        print(record)

    if not records:
        print("No activity logs found.")


# 12. COMBINE SQL SERVER AND MONGODB DATA
def display_combined_data():

    learners = learner_dao.get_all_learners()

    print("\n========== COMBINED LEARNER DATA ==========")

    for learner in learners:

        learner_id = learner[0]

        progress = learner_dao.get_learner_progress(
            learner_id
        )

        feedback = feedback_repository.filter_feedback_by_learner(
            learner_id
        )

        print("\nLearner ID:", learner_id)
        print("Learner Name:", learner[1])
        print("Email:", learner[2])

        print("Course Progress:")

        for record in progress:
            print(record)

        print("Feedback:")

        if feedback:
            for item in feedback:
                print(item)
        else:
            print("No feedback submitted.")


# 13. PROCESS ONE LEARNER
def process_learner(learner):

    learner_id = learner[0]

    progress = learner_dao.get_learner_progress(
        learner_id
    )

    feedback = feedback_repository.filter_feedback_by_learner(
        learner_id
    )

    return {
        "learner_id": learner_id,
        "learner_name": learner[1],
        "progress_count": len(progress),
        "feedback_count": len(feedback)
    }


# 14. CONCURRENT PROCESSING OF 50 LEARNERS
def concurrent_learner_processing():

    print("\n========== CONCURRENT PROCESSING ==========")

    # Create 50 learners in memory for demonstration.
    learners = [
        (i, f"Learner_{i}", f"learner{i}@gmail.com")
        for i in range(1, 51)
    ]

    results = []

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = [
            executor.submit(process_learner, learner)
            for learner in learners
        ]

        for future in as_completed(futures):

            try:
                result = future.result()
                results.append(result)

            except Exception as e:
                print("Learner processing failed:", e)

    print("\nTotal Learners Submitted:", len(learners))
    print("Successfully Processed:", len(results))

    for result in sorted(
        results, key=lambda item: item["learner_id"]
    ):
        print(result)


# MAIN MENU
def main():

    while True:

        print("\n========== LEARNER FEEDBACK MANAGEMENT ==========")

        print("1. Display All Learners")
        print("2. Add Learner")
        print("3. Display Learner Progress")
        print("4. Update Course Progress")
        print("5. Add Feedback")
        print("6. Display All Feedback")
        print("7. Update Feedback")
        print("8. Delete Feedback")
        print("9. Filter Feedback by Rating")
        print("10. Display Feedback Projection")
        print("11. Display Activity Logs")
        print("12. Display Combined SQL and MongoDB Data")
        print("13. Concurrent Processing of 50 Learners")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":
                display_learners()

            elif choice == "2":
                add_learner()

            elif choice == "3":
                display_progress()

            elif choice == "4":
                update_progress()

            elif choice == "5":
                add_feedback()

            elif choice == "6":
                display_feedback()

            elif choice == "7":
                update_feedback()

            elif choice == "8":
                delete_feedback()

            elif choice == "9":
                filter_feedback()

            elif choice == "10":
                display_projection()

            elif choice == "11":
                display_activity_logs()

            elif choice == "12":
                display_combined_data()

            elif choice == "13":
                concurrent_learner_processing()

            elif choice == "0":
                print("Exiting Learner Feedback Management System.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print("Invalid Input:", e)

        except Exception as e:
            print("Operation Failed:", e)


if __name__ == "__main__":

    try:
        main()

    finally:
        feedback_repository.close()

