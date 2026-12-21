from enum import Enum, unique


@unique
class AudioType(str, Enum):
    """ Type of audio to search for."""
    MUSIC = "music"
    ORIGINAL_SOUND = "original_sound"
