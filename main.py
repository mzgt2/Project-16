from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
for item in question_data:
    questions = Question(item["question"], item["correct_answer"])
    question_bank.append(questions)
quiz = QuizBrain(question_bank)

while quiz.still_has_questions():
   quiz.next_q()
