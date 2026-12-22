
USE nexora_db;

-- Add admin/student role to existing users table

-- Create question bank table
CREATE TABLE IF NOT EXISTS questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question_text TEXT NOT NULL,
    topic VARCHAR(80) NOT NULL,
    company VARCHAR(100) NOT NULL DEFAULT 'General',
    difficulty ENUM('Easy', 'Medium', 'Hard') NOT NULL DEFAULT 'Easy',
    question_type ENUM('Technical', 'HR', 'Aptitude') NOT NULL DEFAULT 'Technical',
    answer TEXT NOT NULL,
    explanation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
);

-- Add pre-loaded questions
INSERT INTO questions
(question_text, topic, company, difficulty, question_type, answer, explanation)
VALUES
('What is a variable in Python?', 'Python', 'General', 'Easy', 'Technical',
 'A variable is a name used to store or refer to a value.',
 'Python variables do not require explicit type declarations.'),

('What is the difference between a list and a tuple?',
 'Python', 'General', 'Medium', 'Technical',
 'A list is mutable, while a tuple is immutable.',
 'Mutable objects can be changed after creation.'),

('What is a primary key in DBMS?', 'DBMS', 'General', 'Easy', 'Technical',
 'A primary key uniquely identifies each row in a table.',
 'Primary key values must be unique and cannot be NULL.'),

('What is encapsulation in OOP?', 'OOP', 'General', 'Easy', 'Technical',
 'Encapsulation combines data and methods and controls access to internal state.',
 'It helps protect an object from unintended changes.'),

('What is inheritance in OOP?', 'OOP', 'General', 'Medium', 'Technical',
 'Inheritance allows a class to derive properties and methods from another class.',
 'It supports code reuse.'),

('Tell me about yourself.', 'HR', 'General', 'Easy', 'HR',
 'Briefly explain your education, skills, projects and career goals.',
 'Keep the answer relevant to the job.'),

('Why should we hire you?', 'HR', 'General', 'Medium', 'HR',
 'Explain how your skills and genuine project experience fit the role.',
 'Use relevant examples to support your answer.'),

('What is the time complexity of binary search?',
 'Algorithms', 'General', 'Medium', 'Technical',
 'O(log n) for sorted data when the search space is halved each step.',
 'Binary search repeatedly halves the search interval.'),

('What is the output of 2 ** 3 in Python?',
 'Python', 'General', 'Easy', 'Technical',
 '8', 'The ** operator performs exponentiation.'),

('What is a foreign key?', 'DBMS', 'General', 'Easy', 'Technical',
 'A foreign key references a key in another table.',
 'It helps maintain relationships between tables.'),

('What is a process in an operating system?',
 'Operating System', 'General', 'Easy', 'Technical',
 'A process is a program in execution.',
 'A process has its own execution state and resources.'),

('What is the difference between == and is in Python?',
 'Python', 'General', 'Medium', 'Technical',
 '== compares values; is checks object identity.',
 'Different objects can have equal values.')
;

CREATE TABLE IF NOT EXISTS mock_interviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    category VARCHAR(50) NOT NULL,
    total_questions INT DEFAULT 0,
    score INT DEFAULT 0,
    status VARCHAR(20) DEFAULT 'In Progress',
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS mock_interview_answers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    interview_id INT NOT NULL,
    question_id INT NOT NULL,
    user_answer TEXT,
    FOREIGN KEY (interview_id)
        REFERENCES mock_interviews(id)
        ON DELETE CASCADE,
    FOREIGN KEY (question_id)
        REFERENCES questions(id)
);
