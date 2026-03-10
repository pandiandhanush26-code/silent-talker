import cv2
import mediapipe as mp
from typing import Tuple, Optional, Any


class GestureDetector:
    """
    Encapsulates MediaPipe hand tracking and the rule-based
    finger-count-to-gesture mapping currently used in the app.

    A future AI model (TensorFlow / PyTorch) can be passed in via the
    `model` parameter and used inside `detect_gesture` instead of, or in
    addition to, the simple finger counting logic.
    """

    def __init__(
        self,
        model: Optional[Any] = None,
        max_num_hands: int = 2,
        detection_confidence: float = 0.5,
        tracking_confidence: float = 0.5,
    ) -> None:
        self.model = model

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )
        self.mp_draw = mp.solutions.drawing_utils

        # Same fingertip indices as in the original main.py
        self.tip_ids = [4, 8, 12, 16, 20]

    def _count_fingers(self, frame, hand_landmarks) -> int:
        """Replicates the original finger-counting heuristic."""
        lm_list = []

        for _, lm in enumerate(hand_landmarks.landmark):
            h, w, c = frame.shape
            cx, cy = int(lm.x * w), int(lm.y * h)
            lm_list.append((cx, cy))

        if not lm_list:
            return 0

        finger_count = 0

        # Thumb
        if lm_list[self.tip_ids[0]][0] > lm_list[self.tip_ids[0] - 1][0]:
            finger_count += 1

        # Other fingers
        for idx in range(1, 5):
            if lm_list[self.tip_ids[idx]][1] < lm_list[self.tip_ids[idx] - 2][1]:
                finger_count += 1

        return finger_count

    @staticmethod
    def _map_finger_count_to_text(finger_count: int) -> str:
        """Maps finger count to the same words as the original app."""
        if finger_count == 0:
            return "HELLO"
        if finger_count == 1:
            return "YES"
        if finger_count == 2:
            return "NO"
        if finger_count == 3:
            return "THANK YOU"
        if finger_count == 4:
            return "PLEASE"
        if finger_count == 5:
            return "HI"
        return ""

    def detect_gesture(self, frame) -> Tuple[str, Any]:
        """
        Runs hand tracking on the given BGR frame, draws landmarks,
        and returns (gesture_text, processed_frame).

        For now, this uses the original rule-based finger counting.
        In the future, you can plug in an AI model by using `self.model`
        and feeding it landmarks or cropped hand images here.
        """
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)

        finger_count = 0

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw landmarks on the frame
                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                )

                # Rule-based finger counting
                finger_count = self._count_fingers(frame, hand_landmarks)

                # Only use the first detected hand for now
                break

        text = self._map_finger_count_to_text(finger_count)
        return text, frame

