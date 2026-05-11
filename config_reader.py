"""JSON configuration reader for question banks."""

import json
from pathlib import Path


class ConfigReader:
    """Reads question banks from JSON configuration files."""

    def __init__(self, questions_dir="questions"):
        """Initialize the config reader.
        
        Args:
            questions_dir: Directory containing question bank JSON files.
        """
        self.questions_dir = Path(questions_dir)

    def read_question_bank(self, filename):
        """Read a question bank from a JSON file.
        
        Args:
            filename: Name of the JSON file to read.
            
        Returns:
            List of question dictionaries with type, text, correct_answer, and options.
            
        Raises:
            FileNotFoundError: If the file doesn't exist.
            ValueError: If the JSON is invalid or missing required fields.
        """
        filepath = self.questions_dir / filename
        
        if not filepath.exists():
            raise FileNotFoundError(f"Question bank not found: {filepath}")
        
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        questions = data.get('questions', [])
        return questions

    def validate_question(self, question_data):
        """Validate a single question's structure.
        
        Args:
            question_data: Dictionary containing question fields.
            
        Returns:
            True if valid.
            
        Raises:
            ValueError: If the question is missing required fields.
        """
        required_fields = ['type', 'text', 'correct_answer']
        
        for field in required_fields:
            if field not in question_data:
                raise ValueError(f"Question missing required field: {field}")
        
        if question_data['type'] not in ('multiple-choice', 'short-answer'):
            raise ValueError(f"Invalid question type: {question_data['type']}")
        
        if question_data['type'] == 'multiple-choice':
            if 'options' not in question_data:
                raise ValueError("Multiple-choice question missing options array")
            if not isinstance(question_data['options'], list) or len(question_data['options']) < 2:
                raise ValueError("Multiple-choice question must have at least 2 options")
        
        return True

    def load_questions(self, filename):
        """Load and validate questions from a JSON file.
        
        Args:
            filename: Name of the JSON file to read.
            
        Returns:
            List of validated question dictionaries.
        """
        raw_questions = self.read_question_bank(filename)
        
        validated_questions = []
        for question in raw_questions:
            self.validate_question(question)
            validated_questions.append(question)
        
        return validated_questions
