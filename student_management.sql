CREATE DATABASE StudentDB;
USE StudentDB;

CREATE TABLE Students (
    StudentID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    DOB DATE,
    Gender ENUM('Male', 'Female', 'Other'),
    Class VARCHAR(20),
    Email VARCHAR(100) UNIQUE
);

CREATE TABLE Subjects (
    SubjectID INT AUTO_INCREMENT PRIMARY KEY,
    SubjectName VARCHAR(100) NOT NULL UNIQUE,
    Credits INT NOT NULL
);
CREATE TABLE Scores (
    ScoreID INT AUTO_INCREMENT PRIMARY KEY,
    StudentID INT,
    SubjectID INT,
    Marks DECIMAL(5,2),
    Grade CHAR(2),
    FOREIGN KEY (StudentID) REFERENCES Students(StudentID) ON DELETE CASCADE,
    FOREIGN KEY (SubjectID) REFERENCES Subjects(SubjectID) ON DELETE CASCADE
);
INSERT INTO Students (Name, DOB, Gender, Class, Email) VALUES
('Aarav Sharma', '2005-03-15', 'Male', '10A', 'aarav.sharma@example.com'),
('Ananya Verma', '2006-07-22', 'Female', '10A', 'ananya.verma@example.com'),
('Rohan Gupta', '2005-11-05', 'Male', '10B', 'rohan.gupta@example.com'),
('Isha Mehta', '2006-02-18', 'Female', '10B', 'isha.mehta@example.com'),
('Karan Singh', '2005-09-30', 'Male', '10A', 'karan.singh@example.com');

INSERT INTO Subjects (SubjectName, Credits) VALUES
('Mathematics', 4),
('Science', 3),
('English', 2);

INSERT INTO Scores (StudentID, SubjectID, Marks, Grade) VALUES
(1, 1, 88.50, 'A'),
(1, 2, 76.00, 'B'),
(1, 3, 90.00, 'A'),

(2, 1, 95.00, 'A'),
(2, 2, 89.00, 'A'),
(2, 3, 92.00, 'A'),

(3, 1, 67.00, 'C'),
(3, 2, 72.50, 'B'),
(3, 3, 80.00, 'B'),

(4, 1, 85.00, 'A'),
(4, 2, 79.00, 'B'),
(4, 3, 88.00, 'A'),

(5, 1, 60.00, 'D'),
(5, 2, 65.00, 'C'),
(5, 3, 70.00, 'C');

SELECT * FROM Students;
SELECT S.Name, Sub.SubjectName, Sc.Marks, Sc.Grade
FROM Scores Sc
JOIN Students S ON Sc.StudentID = S.StudentID
JOIN Subjects Sub ON Sc.SubjectID = Sub.SubjectID;

SELECT Sub.SubjectName, AVG(Sc.Marks) AS AvgMarks
FROM Scores Sc
JOIN Subjects Sub ON Sc.SubjectID = Sub.SubjectID
GROUP BY Sub.SubjectName;

SELECT S.Name, AVG(Sc.Marks) AS AvgMarks
FROM Students S
JOIN Scores Sc ON S.StudentID = Sc.StudentID
GROUP BY S.Name
ORDER BY AvgMarks DESC;
SELECT * FROM Students;



