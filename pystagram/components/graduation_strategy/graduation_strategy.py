from enum import Enum, unique


@unique
class GraduationStrategy(str, Enum):
    """ Condition for a trial reel, only shown to non-followers, to be shared with followers."""
    # Graduated by the user in the Instagram app.
    MANUAL = "MANUAL"
    # Graduated automatically if the reel performs well.
    SS_PERFORMANCE = "SS_PERFORMANCE"
