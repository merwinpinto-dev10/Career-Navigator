# Personal Career Navigator - Data Files

This directory contains data files used by the Personal Career Navigator application.

## Files

### 1. `quiz_questions.json`
Contains the career assessment quiz questions with:
- 10 multiple-choice questions
- Each question mapped to interests, skills, and personality traits
- Used by the frontend quiz interface

### 2. `test_questions.json`
Contains questions for aptitude tests and trivia quizzes:
- **Aptitude Test**: 10 questions covering mathematics, logical reasoning, and verbal reasoning
- **Trivia Quiz**: 10 career-related trivia questions
- Includes correct answers, explanations, and point values

### 3. `sample_users.json`
Sample user data for testing purposes:
- 3 test users with different profiles
- Includes quiz history and recommendations
- Test password: `password` (for all users)

### 4. `reference_data.json`
Reference information used throughout the application:
- Education levels and descriptions
- Career categories with icons
- Skills taxonomy (technical, soft, business, creative)
- Work environment types
- Salary ranges by level
- Personality type descriptions

## Usage

These data files can be used to:
1. **Populate the database** with initial data
2. **Test the application** with realistic scenarios
3. **Reference** for validation and dropdowns
4. **Extend functionality** by adding more questions or categories

## Note

The main career database is stored in `recommendation/career_data.py`, not in this data folder.
