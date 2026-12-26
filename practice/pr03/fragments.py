"""Фрагменти для самостійного рефакторингу (рівень екзаменаційного завдання)."""

MIN_PASSING_RATING = 30
HIGH_AVERAGE_THRESHOLD = 45
MEDIUM_AVERAGE_THRESHOLD = 40

HIGH_BONUS = 1000
MEDIUM_BONUS = 500
NO_BONUS = 0


def bonus(ratings, activity):
    """Фрагмент 3. Премія студентові за рейтингами модулів."""
    if any(rating < MIN_PASSING_RATING for rating in ratings):
        return NO_BONUS

    average = sum(ratings) / len(ratings)

    if average >= HIGH_AVERAGE_THRESHOLD or (
        average >= MEDIUM_AVERAGE_THRESHOLD and activity
    ):
        return HIGH_BONUS
    if average >= MEDIUM_AVERAGE_THRESHOLD:
        return MEDIUM_BONUS
    return NO_BONUS
