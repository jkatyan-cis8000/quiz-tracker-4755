"""Main entry point for the Quiz Tracker application."""

import argparse
import json

from config import APP_NAME, APP_VERSION
from question import MultipleChoiceQuestion, ShortAnswerQuestion
from quiz_engine import QuizEngine


def load_questions_from_json(filepath):
    """Load questions from a JSON file.
    
    Args:
        filepath: Path to the JSON file containing questions.
        
    Returns:
        List of Question instances.
    """
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    questions = []
    for q in data['questions']:
        if q['type'] == 'multiple-choice':
            question = MultipleChoiceQuestion(
                question_text=q['text'],
                correct_answer=q['correct_answer'],
                options=q['options'],
                category=q.get('category', 'general')
            )
        elif q['type'] == 'short-answer':
            question = ShortAnswerQuestion(
                question_text=q['text'],
                correct_answer=q['correct_answer'],
                category=q.get('category', 'general')
            )
        else:
            raise ValueError(f"Unknown question type: {q['type']}")
        
        questions.append(question)
    
    return questions


def create_parser():
    """Create argument parser for the CLI.
    
    Returns:
        argparse.ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(
        description=f"{APP_NAME} v{APP_VERSION} - A trivia quiz application"
    )
    
    parser.add_argument(
        '-f', '--file',
        required=True,
        help='Path to JSON file containing questions'
    )
    
    parser.add_argument(
        '--show-correct',
        action='store_true',
        help='Show correct answers after each question'
    )
    
    parser.add_argument(
        '-v', '--version',
        action='version',
        version=f'{APP_NAME} {APP_VERSION}'
    )
    
    return parser


def main():
    """Main entry point for the quiz application."""
    parser = create_parser()
    args = parser.parse_args()
    
    try:
        questions = load_questions_from_json(args.file)
    except FileNotFoundError:
        print(f"Error: File not found: {args.file}")
        return 1
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in file: {e}")
        return 1
    except ValueError as e:
        print(f"Error: {e}")
        return 1
    
    engine = QuizEngine(show_correct_answers=args.show_correct)
    
    for question in questions:
        engine.add_question(question)
    
    print(f"\nStarting quiz with {len(questions)} questions...")
    engine.run_quiz()
    engine.show_results()
    
    return 0


if __name__ == '__main__':
    exit(main())
