class Question:
    """Stores one question and checks a player's answer."""

    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = str(answer).strip()
        self.choices = choices or []

    def check(self, player_answer):
        given = str(player_answer).strip().lower()
        correct = self.answer.lower()

        # Multiple-choice answers are accepted as letters (A, B, C, D).
        if self.choices:
            return given == correct

        # Typed answers ignore letter case.
        return given == correct


class Deck:
    """A subject deck containing Question objects."""

    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(item["text"], item["answer"], item.get("choices", []))
            for item in questions
        ]


class QuizSession:
    """Runs one quiz round and returns its result."""

    def __init__(self, deck):
        self.deck = deck

    def run(self, ask):
        score = 0
        wrong_questions = []

        for number, question in enumerate(self.deck.questions, start=1):
            print(f"\nQuestion {number}: {question.text}")

            if question.choices:
                for option in question.choices:
                    print("  " + option)
                answer = ask("Enter option (A/B/C/D): ")
            else:
                answer = ask("Your answer: ")

            if question.check(answer):
                print("Correct!")
                score += 1
            else:
                print(f"Incorrect. Correct answer: {question.answer}")
                wrong_questions.append({
                    "text": question.text,
                    "answer": question.answer,
                    "choices": question.choices
                })

        return {
            "deck": self.deck.name,
            "score": score,
            "total": len(self.deck.questions),
            "wrong_questions": wrong_questions
        }
