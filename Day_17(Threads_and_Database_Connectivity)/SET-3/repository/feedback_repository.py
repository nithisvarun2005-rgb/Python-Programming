from datetime import datetime, timezone
import time

from pymongo import ASCENDING, DESCENDING
from pymongo.errors import (
    PyMongoError,
    AutoReconnect,
    NetworkTimeout
)

from util.db_connection import DBConnection


class FeedbackRepository:

    def __init__(self):

        self.client = DBConnection.get_mongo_connection()

        self.database = self.client["Day17LearnerDB"]

        self.feedback_collection = self.database["feedback"]

        self.activity_collection = self.database["activity_logs"]

        self.create_indexes()

    # 1. CREATE INDEXES
    def create_indexes(self):

        self.feedback_collection.create_index(
            [("feedback_id", ASCENDING)],
            unique=True
        )

        self.feedback_collection.create_index(
            [("learner_id", ASCENDING)]
        )

        self.feedback_collection.create_index(
            [("rating", DESCENDING)]
        )

        # TTL INDEX: Automatically removes expired activity logs
        self.activity_collection.create_index(
            [("created_at", ASCENDING)],
            expireAfterSeconds=2592000
        )

        print("MongoDB indexes created successfully.")

    # 2. RETRY DATABASE OPERATIONS
    def execute_with_retry(self, operation, retries=3):

        for attempt in range(retries):

            try:
                return operation()

            except (AutoReconnect, NetworkTimeout):

                if attempt == retries - 1:
                    raise

                print(
                    f"MongoDB retry attempt {attempt + 1}"
                )

                time.sleep(1)

            except PyMongoError:
                raise

    # 3. INSERT FEEDBACK
    def add_feedback(
        self,
        feedback_id,
        learner_id,
        course_name,
        rating,
        comments
    ):

        if rating < 1 or rating > 5:
            raise ValueError(
                "Rating must be between 1 and 5."
            )

        feedback = {
            "feedback_id": feedback_id,
            "learner_id": learner_id,
            "course_name": course_name,
            "rating": rating,
            "comments": comments,
            "created_at": datetime.now(timezone.utc)
        }

        result = self.execute_with_retry(
            lambda: self.feedback_collection.insert_one(feedback)
        )

        print("Feedback added successfully.")

        return result.inserted_id

    # 4. GET FEEDBACK BY ID
    def get_feedback(self, feedback_id):

        return self.execute_with_retry(
            lambda: self.feedback_collection.find_one(
                {"feedback_id": feedback_id}
            )
        )

    # 5. GET ALL FEEDBACK
    def get_all_feedback(self):

        return list(
            self.execute_with_retry(
                lambda: self.feedback_collection.find().sort(
                    "created_at", DESCENDING
                )
            )
        )

    # 6. UPDATE FEEDBACK
    def update_feedback(self, feedback_id, rating, comments):

        if rating < 1 or rating > 5:
            raise ValueError(
                "Rating must be between 1 and 5."
            )

        result = self.execute_with_retry(
            lambda: self.feedback_collection.update_one(
                {"feedback_id": feedback_id},
                {
                    "$set": {
                        "rating": rating,
                        "comments": comments,
                        "updated_at": datetime.now(timezone.utc)
                    }
                }
            )
        )

        if result.matched_count == 0:
            raise ValueError("Feedback not found.")

        print("Feedback updated successfully.")

    # 7. DELETE FEEDBACK
    def delete_feedback(self, feedback_id):

        result = self.execute_with_retry(
            lambda: self.feedback_collection.delete_one(
                {"feedback_id": feedback_id}
            )
        )

        if result.deleted_count == 0:
            raise ValueError("Feedback not found.")

        print("Feedback deleted successfully.")

    # 8. FILTER FEEDBACK BY RATING
    def filter_feedback_by_rating(self, rating):

        return list(
            self.execute_with_retry(
                lambda: self.feedback_collection.find(
                    {"rating": rating}
                )
            )
        )

    # 9. FILTER FEEDBACK BY LEARNER
    def filter_feedback_by_learner(self, learner_id):

        return list(
            self.execute_with_retry(
                lambda: self.feedback_collection.find(
                    {"learner_id": learner_id}
                )
            )
        )

    # 10. PROJECTION: DISPLAY SELECTED FIELDS
    def get_feedback_projection(self):

        return list(
            self.execute_with_retry(
                lambda: self.feedback_collection.find(
                    {},
                    {
                        "_id": 0,
                        "feedback_id": 1,
                        "learner_id": 1,
                        "course_name": 1,
                        "rating": 1
                    }
                )
            )
        )

    # 11. LOG LEARNER ACTIVITY
    def log_activity(self, learner_id, activity, status):

        document = {
            "learner_id": learner_id,
            "activity": activity,
            "status": status,
            "created_at": datetime.now(timezone.utc)
        }

        self.execute_with_retry(
            lambda: self.activity_collection.insert_one(document)
        )

        print("Activity logged successfully.")

    # 12. GET ACTIVITY LOGS
    def get_activity_logs(self, learner_id):

        return list(
            self.execute_with_retry(
                lambda: self.activity_collection.find(
                    {"learner_id": learner_id}
                ).sort("created_at", DESCENDING)
            )
        )

    # 13. CLOSE CONNECTION
    def close(self):

        if self.client:
            self.client.close()
            print("MongoDB connection closed.")
