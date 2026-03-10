-import time

import cv2
from flask import Flask, Response, jsonify, render_template, request

from gesture_detector import GestureDetector
from sentence_builder import SentenceBuilder
from utils.camera import create_camera
from voice_engine import speak_async


app = Flask(__name__)

# Core components
camera = create_camera()
gesture_detector = GestureDetector()
sentence_builder = SentenceBuilder()


def generate_frames():
    """
    Main video frame generator for Flask streaming.

    This function preserves the original behavior:
    - Opens the camera once and reads frames in a loop
    - Uses MediaPipe-based finger counting to map gestures to words
    - Builds a sentence from unique consecutive words
    - Speaks each new word using pyttsx3 on a background thread
    - Draws the detected sign and sentence on the video frame
    """
    while True:
        success, frame = camera.read()
        if not success:
            break

        # Mirror image for a more natural interaction
        frame = cv2.flip(frame, 1)

        # Hand gesture detection (MediaPipe + rule-based mapping)
        text, frame = gesture_detector.detect_gesture(frame)

        # Update sentence and decide whether to speak
        added, sentence = sentence_builder.update_with_gesture(text)

        if added and text:
            speak_async(text)
            # Same small delay as the original implementation
            time.sleep(0.3)

        # Overlay detected sign and sentence on the frame
        cv2.putText(
            frame,
            f"Sign: {text}",
            (20, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0, 255, 0),
            3,
        )

        cv2.putText(
            frame,
            f"Sentence: {sentence}",
            (20, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2,
        )

        ret, buffer = cv2.imencode(".jpg", frame)
        if not ret:
            continue

        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n"
        )


@app.route("/")
def index():
    """Main dashboard UI."""
    return render_template("index.html")


@app.route("/video")
def video():
    """MJPEG stream endpoint consumed by the dashboard <img> tag."""
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )


@app.route("/status")
def status():
    """
    Lightweight JSON endpoint exposing the current detected gesture
    and the built sentence so the frontend can display them.
    """
    return jsonify(sentence_builder.to_dict())


@app.route("/reset_sentence", methods=["POST"])
def reset_sentence():
    """
    Clear the current sentence and gesture history.

    Used by the Reset button in the dashboard UI.
    """
    sentence_builder.reset()
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)

