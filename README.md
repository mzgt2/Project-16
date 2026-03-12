# Project-16
One Piece quiz game
# One Piece Trivia Quiz 🏴‍☠️

A command-line trivia quiz game built with Object-Oriented Programming, featuring 30 true/false questions about the anime/manga series One Piece.

## Project Structure
```
one-piece-quiz/
│
├── main.py              # Main program - initializes and runs the quiz
├── question_model.py    # Question class - models individual questions
├── quiz_brain.py        # QuizBrain class - manages quiz logic and scoring
└── data.py              # question_data - 30 One Piece trivia questions
```

## Requirements

- Python 3.x
- No external libraries needed

## How to Run
```bash
python main.py
```

## Project Components

### 1. **Question Class** (question_model.py)
Models individual quiz questions.

**Attributes:**
- `text` - The question text
- `answer` - The correct answer (True/False)

### 2. **QuizBrain Class** (quiz_brain.py)
Manages the quiz flow, question progression, and scoring.

**Attributes:**
- `question_number` - Tracks current question index
- `question_list` - List of Question objects
- `score` - Player's current score

**Methods:**
- `still_has_questions()` - Checks if quiz has more questions
- `next_q()` - Displays next question and gets user input
- `check_answer(user_answer, correct_answer)` - Validates answer and updates score

### 3. **Question Data** (data.py)
Contains 30 true/false questions categorized by difficulty:
- **Easy (Questions 1-10)**: Basic crew members, abilities, ships
- **Medium (Questions 11-20)**: Story arcs, Devil Fruits, organizations
- **Hard (Questions 21-30)**: Ancient weapons, Void Century, deep lore

## How It Works

### Quiz Flow
```
1. Load questions from data.py
2. Create Question objects for each question
3. Initialize QuizBrain with question bank
4. Loop through questions:
   - Display question
   - Get user answer (True/False)
   - Check answer
   - Update score
   - Show feedback
5. Display final score
```

### Example Gameplay
```
Q.1: Monkey D. Luffy's signature attack is the Gum-Gum Pistol. (True/False): true
You got it right!
The correct answer was True
Your current score is: 1/1


Q.2: Zoro uses a fighting style that involves two swords. (True/False): true
That's wrong
The correct answer was False
Your current score is: 1/2


Q.3: Nami originally joined the Straw Hats as a navigator. (True/False): true
You got it right!
The correct answer was True
Your current score is: 2/3

...

You've completed the quiz.
Your final score was 24/30.
```

## Features

✅ **Object-Oriented Design** - Clean class structure  
✅ **30 Trivia Questions** - Covering easy, medium, and hard difficulty  
✅ **Score Tracking** - Real-time score updates  
✅ **Case-Insensitive Input** - Accepts "True", "true", "TRUE", etc.  
✅ **Answer Validation** - Immediate feedback on correctness  
✅ **Progress Display** - Shows current score after each question  
✅ **Final Score Report** - Summary at quiz completion  

## Question Categories

| Difficulty | Questions | Topics |
|-----------|-----------|---------|
| **Easy** | 1-10 | Straw Hat crew, basic abilities, ships |
| **Medium** | 11-20 | Devil Fruits, story arcs, organizations |
| **Hard** | 21-30 | Ancient weapons, Void Century, deep lore |

## Code Highlights

### Object Creation Pattern
```python
# Converting raw data into Question objects
question_bank = []
for item in question_data:
    questions = Question(item["question"], item["correct_answer"])
    question_bank.append(questions)
```

### Quiz Loop
```python
# Main game loop
quiz = QuizBrain(question_bank)
while quiz.still_has_questions():
    quiz.next_q()
```

### Answer Checking
```python
# Case-insensitive validation
if user_answer.lower() == correct_answer.lower():
    print("You got it right!")
    self.score += 1
```

## OOP Principles Demonstrated

| Principle | Implementation |
|-----------|----------------|
| **Encapsulation** | Question and QuizBrain classes manage their own data |
| **Separation of Concerns** | Data, models, and logic in separate files |
| **Abstraction** | QuizBrain hides complexity of quiz management |
| **Single Responsibility** | Each class has one clear purpose |

## Customization

### Add Your Own Questions
Edit `data.py` and follow this format:
```python
{
    "type": "boolean",
    "difficulty": "easy",
    "category": "Entertainment: One Piece",
    "question": "Your question here?",
    "correct_answer": "True",
    "incorrect_answers": ["False"]
}
```

### Change Quiz Length
The quiz automatically adapts to the number of questions in `question_data`.

### Modify Scoring
Edit the `check_answer()` method in `quiz_brain.py` to implement different scoring systems.

## What I Learned

Building this quiz application taught me:

- **Class design** - Creating reusable, logical class structures
- **Object initialization** - Using `__init__()` constructors effectively
- **List comprehension alternatives** - Building object lists from data
- **State management** - Tracking quiz progress with instance variables
- **Method organization** - Separating concerns into focused methods
- **Data modeling** - Representing questions as objects vs dictionaries
- **Program flow control** - Using methods to control quiz progression
- **Input validation** - Handling case-insensitive user input
- **Feedback loops** - Providing real-time user feedback
- **Modular design** - Organizing code across multiple files

This project reinforced OOP fundamentals and demonstrated how to build interactive applications with clean architecture.

## Future Enhancements

- Add multiple choice questions (not just True/False)
- Implement difficulty-based scoring (harder questions worth more)
- Add timer for each question
- Create a GUI version with Tkinter
- Save high scores to a file
- Add question categories and let users choose topics
- Implement streak bonuses for consecutive correct answers
- Add hint system that costs points

Ready to test your One Piece knowledge? ⚓

Enjoy the quiz! 🏴‍☠️
