import cv2


def create_camera(index: int = 0, width: int = 640, height: int = 480) -> cv2.VideoCapture:
    """Create and configure a VideoCapture instance."""
    camera = cv2.VideoCapture(index)
    camera.set(3, width)
    camera.set(4, height)
    return camera

