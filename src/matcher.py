
import numpy as np
import face_recognition

class FaceMatcher:
    """
    Compares a query face encoding with stored encodings
    """

    def __init__(self, database, threshold=0.6):
        self.database = database
        self.threshold = threshold

    def find_match(self, query_encoding):
        stored_faces = self.database.fetch_all_faces()

        if len(stored_faces) == 0:
            return None, None

        encodings = []
        names = []

        for person_name, image_name, encoding in stored_faces:
            encodings.append(encoding)
            names.append(person_name)

        distances = face_recognition.face_distance(encodings, query_encoding)
        min_distance = np.min(distances)
        best_index = np.argmin(distances)

        if min_distance <= self.threshold:
            return names[best_index], min_distance
        else:
            return "Unknown", min_distance
