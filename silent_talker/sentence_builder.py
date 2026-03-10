from dataclasses import dataclass
from typing import Tuple, Dict


@dataclass
class SentenceState:
    """Holds the current gesture text and full sentence."""

    current_text: str = ""
    last_text: str = "START"
    sentence: str = ""


class SentenceBuilder:
    """
    Manages the detected gesture text and the accumulated sentence.

    This class preserves the original logic:
    - Only adds a word when it changes (prevents rapid repeats)
    - Starts from an initial "START" marker
    """

    def __init__(self) -> None:
        self._state = SentenceState()

    def update_with_gesture(self, text: str) -> Tuple[bool, str]:
        """
        Update state with the latest detected gesture text.

        Returns (added, sentence):
        - added: True if the word was appended to the sentence
        - sentence: the current full sentence string
        """
        self._state.current_text = text or ""

        if text and text != self._state.last_text:
            if self._state.sentence:
                self._state.sentence = f"{self._state.sentence} {text}"
            else:
                self._state.sentence = text

            self._state.last_text = text
            return True, self._state.sentence

        return False, self._state.sentence

    def reset(self) -> None:
        """Clear the sentence and reset tracking to the initial state."""
        self._state = SentenceState()

    def to_dict(self) -> Dict[str, str]:
        """Expose a simple dict for JSON responses."""
        return {
            "current_text": self._state.current_text,
            "last_text": self._state.last_text,
            "sentence": self._state.sentence,
        }

