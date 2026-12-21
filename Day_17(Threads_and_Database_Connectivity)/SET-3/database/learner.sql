CREATE DATABASE Day17LearnerDB;
GO

USE Day17LearnerDB;
GO

CREATE TABLE Learners (
    learner_id INT PRIMARY KEY,
    learner_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL
);
GO

CREATE TABLE Enrolments (
    enrolment_id INT IDENTITY(1,1) PRIMARY KEY,
    learner_id INT NOT NULL,
    course_name VARCHAR(100) NOT NULL,
    completion_percentage DECIMAL(5,2) DEFAULT 0,
    enrolment_date DATE DEFAULT GETDATE(),

    CONSTRAINT FK_Enrolments_Learners
    FOREIGN KEY (learner_id)
    REFERENCES Learners(learner_id),

    CONSTRAINT CK_Completion
    CHECK (completion_percentage BETWEEN 0 AND 100)
);
GO

INSERT INTO Learners
    (learner_id, learner_name, email)
VALUES
    (1, 'Arun', 'arun@gmail.com'),
    (2, 'Bala', 'bala@gmail.com'),
    (3, 'Charan', 'charan@gmail.com'),
    (4, 'Deepa', 'deepa@gmail.com'),
    (5, 'Ezhil', 'ezhil@gmail.com');
GO

INSERT INTO Enrolments
    (learner_id, course_name, completion_percentage)
VALUES
    (1, 'Python', 85),
    (2, 'Java', 70),
    (3, 'Python', 95),
    (4, 'SQL', 60),
    (5, 'MongoDB', 90);
GO

CREATE OR ALTER VIEW vw_LearnerProgress
AS
SELECT
    l.learner_id,
    l.learner_name,
    l.email,
    e.enrolment_id,
    e.course_name,
    e.completion_percentage,
    e.enrolment_date
FROM Learners l
INNER JOIN Enrolments e
    ON l.learner_id = e.learner_id;
GO

SELECT * FROM vw_LearnerProgress;
GO
