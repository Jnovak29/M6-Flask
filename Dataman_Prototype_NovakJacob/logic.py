import random
import store


def check_answer(user_answer, correct_answer):
    return int(user_answer) == int(correct_answer)


def submit_answer(learner_id, user_answer, correct_answer):

    correct = check_answer(user_answer, correct_answer)

    store.save_result(learner_id, correct)

    return correct


def get_progress(learner_id):
    return store.get_progress(learner_id)


def generate_problem():

    operation = random.choice(["+", "-", "*", "/"])

    if operation == "+":

        a = random.randint(1, 20)
        b = random.randint(1, 20)
        answer = a + b

    elif operation == "-":

        a = random.randint(1, 20)
        b = random.randint(1, a)
        answer = a - b

    elif operation == "*":

        a = random.randint(1, 12)
        b = random.randint(1, 12)
        answer = a * b

    else:

        b = random.randint(1, 12)
        answer = random.randint(1, 12)
        a = b * answer

    return a, operation, b, answer

def complete_activity(learner_id):
    store.complete_activity(learner_id)

