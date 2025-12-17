
import face_recognition
import os

class FaceEncoder:
    """
    Responsible for:
    - Loading images
    - Detecting faces
    - Generating face embeddings
    """

    def __init__(self, model="hog"):
        self.model = model   # 'hog' is CPU friendly

    def encode_image(self, image_path):
        """
        Returns a list of face encodings for the image
        """
        image = face_recognition.load_image_file(image_path)
        locations = face_recognition.face_locations(image, model=self.model)

        if len(locations) == 0:
            return []

        encodings = face_recognition.face_encodings(image, locations)
        return encodings
