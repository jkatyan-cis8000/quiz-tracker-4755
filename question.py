"""Question classes for the Quiz Tracker application."""


class Question:
    """Base class for quiz questions."""

    def __init__(self, question_text, correct_answer, category="general"):
        """Initialize a question.
        
        Args:
            question_text: The question text.
            correct_answer: The correct answer.
            category: Question category (optional).
        """
        self.question_text = question_text
        self.correct_answer = correct_answer
        self.category = category

    def is_correct(self, user_answer):
        """Check if the user's answer is correct.
        
        Args:
            user_answer: The user's provided answer.
            
        Returns:
            True if correct, False otherwise.
        """
        return str(user_answer).strip().lower() == str(self.correct_answer).strip().lower()

    def present(self):
        """Present the question and collect user input.
        
        Returns:
            The user's answer as a string.
        """
        return input(f"{self.question_text} ")


class MultipleChoiceQuestion(Question):
    """A multiple-choice question."""

    def __init__(self, question_text, correct_answer, options, category="general"):
        """Initialize a multiple-choice question.
        
        Args:
            question_text: The question text.
            correct_answer: The correct answer.
            options: List of answer options.
            category: Question category (optional).
        """
        super().__init__(question_text, correct_answer, category)
        self.options = options

    def present(self):
        """Present the question with options and collect user input.
        
        Returns:
            The user's selected answer.
        """
        print(self.question_text)
        for i, option in enumerate(self.options, 1):
            print(f"  {i}. {option}")
        
        while True:
            try:
                choice = int(input("Enter your choice (number): "))
                if 1 <= choice <= len(self.options):
                    return self.options[choice - 1]
                print(f"Please enter a number between 1 and {len(self.options)}")
            except ValueError:
                print("Please enter a valid number")


class ShortAnswerQuestion(Question):
    """A short-answer question."""

    def present(self):
        """Present the question and collect short answer input.
        
        Returns:
            The user's answer as a string.
        """
        return input(f"{self.question_text} ")
