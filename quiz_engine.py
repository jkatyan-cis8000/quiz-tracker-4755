"""Quiz engine for managing quiz flow and scoring."""


class QuizEngine:
    """Engine to manage quiz presentation, scoring, and results."""

    def __init__(self, show_correct_answers=False):
        """Initialize the quiz engine.
        
        Args:
            show_correct_answers: Whether to show correct answers after quiz.
        """
        self.questions = []
        self.score = 0
        self.total_questions = 0
        self.user_answers = []
        self.show_correct_answers = show_correct_answers

    def add_question(self, question):
        """Add a question to the quiz.
        
        Args:
            question: A Question instance to add.
        """
        self.questions.append(question)

    def run_quiz(self):
        """Execute the quiz, presenting questions and collecting answers."""
        self.total_questions = len(self.questions)
        
        for i, question in enumerate(self.questions, 1):
            print(f"\nQuestion {i}: {question.question_text}")
            user_answer = question.present()
            is_correct = question.is_correct(user_answer)
            
            self.user_answers.append({
                'question': question.question_text,
                'user_answer': user_answer,
                'is_correct': is_correct
            })
            
            if is_correct:
                self.score += 1
                print("Correct!")
            else:
                print(f"Incorrect. The correct answer was: {question.correct_answer}")
                if self.show_correct_answers:
                    if hasattr(question, 'options'):
                        print(f"Options: {', '.join(question.options)}")

    def show_results(self):
        """Display quiz results."""
        print("\n" + "=" * 40)
        print("QUIZ RESULTS")
        print("=" * 40)
        print(f"Score: {self.score}/{self.total_questions}")
        print(f"Percentage: {self.score/self.total_questions * 100:.1f}%")
