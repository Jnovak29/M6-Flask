progress = {}


def save_result(learner_id, correct):

    if learner_id not in progress:

        progress[learner_id] = {
            "attempts": 0,
            "correct": 0,
            "incorrect": 0
        }

    progress[learner_id]["attempts"] += 1

    if correct:
        progress[learner_id]["correct"] += 1
    else:
        progress[learner_id]["incorrect"] += 1


def get_progress(learner_id):

    return progress.get(
        learner_id,
        {
            "activities_completed": 0,
            "attempts": 0,
            "correct": 0,
            "incorrect": 0
        }
    )

def complete_activity(learner_id):

    if learner_id not in progress:
        progress[learner_id] = {
            "activities_completed": 0,
            "attempts": 0,
            "correct": 0,
            "incorrect": 0
        }

    if "activities_completed" not in progress[learner_id]:
        progress[learner_id]["activities_completed"] = 0

    progress[learner_id]["activities_completed"] += 1