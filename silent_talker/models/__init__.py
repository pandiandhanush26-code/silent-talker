"""
Models package
--------------

This package is reserved for future AI models (TensorFlow / PyTorch)
that will perform real sign language recognition.

A typical future structure might look like:

    models/
      ├── mediapipe_landmark_model.py   # TF / Torch model on landmarks
      └── hand_image_classifier.py      # CNN on cropped hand images

The `GestureDetector` class in `gesture_detector.py` already accepts
an optional `model` argument so that these models can be plugged into
the existing detection pipeline without changing the Flask app.
"""

