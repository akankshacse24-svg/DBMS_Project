CREATE DATABASE education_system;

USE education_system;

CREATE TABLE students (
student_id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
password VARCHAR(50),
department VARCHAR(50)
);

CREATE TABLE faculty (
faculty_id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
email VARCHAR(100),
password VARCHAR(50),
department VARCHAR(50)
);

CREATE TABLE courses (
course_id INT AUTO_INCREMENT PRIMARY KEY,
course_name VARCHAR(100),
faculty_id INT,
FOREIGN KEY (faculty_id) REFERENCES faculty(faculty_id)
);

CREATE TABLE enrollments (
enroll_id INT AUTO_INCREMENT PRIMARY KEY,
student_id INT,
course_id INT,
FOREIGN KEY (student_id) REFERENCES students(student_id),
FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

CREATE TABLE assignments (
assignment_id INT AUTO_INCREMENT PRIMARY KEY,
course_id INT,
title VARCHAR(100),
description TEXT,
due_date DATE,
FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

CREATE TABLE grades (
grade_id INT AUTO_INCREMENT PRIMARY KEY,
student_id INT,
assignment_id INT,
marks INT,
FOREIGN KEY (student_id) REFERENCES students(student_id),
FOREIGN KEY (assignment_id) REFERENCES assignments(assignment_id)
);

INSERT INTO students(name,email,password,department)
VALUES ('Rahul','rahul@gmail.com','1234','CSE');

INSERT INTO faculty(name,email,password,department)
VALUES ('Dr Sharma','sharma@gmail.com','1234','CSE');

ALTER TABLE students
ADD username VARCHAR(50);

INSERT INTO students(username,password)
VALUES('student1','1234');

ALTER TABLE faculty
ADD username VARCHAR(50);

INSERT INTO courses(course_name) VALUES
('DBMS'),
('Operating System'),
('Computer Networks'),
('Python Programming'),
('Data Structures');
