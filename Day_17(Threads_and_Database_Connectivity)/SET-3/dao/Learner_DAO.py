from util.db_connection import SQLConnectionManager


class LearnerDAO:

    # 1. ADD A NEW LEARNER
    def add_learner(self, learner_id, learner_name, email):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO Learners
                (learner_id, learner_name, email)
                VALUES (?, ?, ?)
                """,
                learner_id, learner_name, email
            )

            print("Learner added successfully.")

    # 2. GET LEARNER BY ID
    def get_learner(self, learner_id):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT learner_id, learner_name, email
                FROM Learners
                WHERE learner_id = ?
                """,
                learner_id
            )

            return cursor.fetchone()

    # 3. DISPLAY ALL LEARNERS
    def get_all_learners(self):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT learner_id, learner_name, email
                FROM Learners
                ORDER BY learner_id
                """
            )

            return cursor.fetchall()

    # 4. UPDATE LEARNER DETAILS
    def update_learner(self, learner_id, learner_name, email):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE Learners
                SET learner_name = ?,
                    email = ?
                WHERE learner_id = ?
                """,
                learner_name, email, learner_id
            )

            if cursor.rowcount == 0:
                raise ValueError("Learner not found.")

            print("Learner details updated successfully.")

    # 5. DELETE LEARNER
    def delete_learner(self, learner_id):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                DELETE FROM Learners
                WHERE learner_id = ?
                """,
                learner_id
            )

            if cursor.rowcount == 0:
                raise ValueError("Learner not found.")

            print("Learner deleted successfully.")

    # 6. ADD COURSE ENROLMENT
    def add_enrolment(self, learner_id, course_name, completion):

        if completion < 0 or completion > 100:
            raise ValueError(
                "Completion must be between 0 and 100."
            )

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO Enrolments
                (learner_id, course_name, completion_percentage)
                VALUES (?, ?, ?)
                """,
                learner_id, course_name, completion
            )

            print("Course enrolment added successfully.")

    # 7. UPDATE COURSE PROGRESS
    def update_progress(self, enrolment_id, completion):

        if completion < 0 or completion > 100:
            raise ValueError(
                "Completion must be between 0 and 100."
            )

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE Enrolments
                SET completion_percentage = ?
                WHERE enrolment_id = ?
                """,
                completion, enrolment_id
            )

            if cursor.rowcount == 0:
                raise ValueError("Enrolment not found.")

            print("Course progress updated successfully.")

    # 8. GET PROGRESS OF ONE LEARNER
    def get_learner_progress(self, learner_id):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT *
                FROM vw_LearnerProgress
                WHERE learner_id = ?
                """,
                learner_id
            )

            return cursor.fetchall()

    # 9. GET ALL LEARNER PROGRESS
    def get_all_progress(self):

        with SQLConnectionManager() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT *
                FROM vw_LearnerProgress
                ORDER BY learner_id
                """
            )

            return cursor.fetchall()
