import os
import sys
import json
import base64
import cv2
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.component import Component
from sdks.novavision.src.helper.executor import Executor
from components.DrawMatches.src.utils.response import build_response_draw_matches
from components.DrawMatches.src.models.PackageModel import PackageModel


class DrawMatches(Component):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))

        self.image_selector_1 = self.request.get_param("InputImage1")
        self.image_selector_2 = self.request.get_param("InputImage2")
        self.sift_match_detections = self.request.get_param("InputSIFTMatchDetections")
        self.match_color_r = self.request.get_param("MatchColorR")
        self.match_color_g = self.request.get_param("MatchColorG")
        self.match_color_b = self.request.get_param("MatchColorB")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        return {}

    def run(self):
        try:
            img1 = Image.get_frame(img=self.image_selector_1, redis_db=self.redis_db)
            img2 = Image.get_frame(img=self.image_selector_2, redis_db=self.redis_db)

            _, buf1 = cv2.imencode('.jpg', img1.value)
            image1 = cv2.imdecode(buf1, cv2.IMREAD_COLOR)

            _, buf2 = cv2.imencode('.jpg', img2.value)
            image2 = cv2.imdecode(buf2, cv2.IMREAD_COLOR)

            detections = self.sift_match_detections
            if isinstance(detections, str):
                detections = json.loads(detections)

            if not detections:
                self.visualization_matches = None
                return build_response_draw_matches(context=self)

            detection = detections[0]
            keypoints_data = detection.get("keyPoints", [])
            connections_data = detection.get("connections", [])

            offset = len(keypoints_data) // 2

            kp1 = []
            kp2 = []
            for i, kp in enumerate(keypoints_data):
                if i < offset:
                    kp1.append(cv2.KeyPoint(
                        x=float(kp["cx"]),
                        y=float(kp["cy"]),
                        size=1.0,
                    ))
                else:
                    kp2.append(cv2.KeyPoint(
                        x=float(kp["cx"]),
                        y=float(kp["cy"]),
                        size=1.0,
                    ))

            good_matches = []
            for conn in connections_data:
                p1 = conn.get("p1", 0)
                p2 = conn.get("p2", 0) - offset
                if 0 <= p1 < len(kp1) and 0 <= p2 < len(kp2):
                    good_matches.append([cv2.DMatch(p1, p2, 0)])

            print(f"[DrawMatches] kp1 count: {len(kp1)}")
            print(f"[DrawMatches] kp2 count: {len(kp2)}")
            print(f"[DrawMatches] good_matches count: {len(good_matches)}")

            match_color = (self.match_color_b, self.match_color_g, self.match_color_r)

            viz_matches = cv2.drawMatchesKnn(
                image1, kp1,
                image2, kp2,
                good_matches,
                None,
                matchColor=match_color,
                singlePointColor=(255, 0, 0),
                flags=cv2.DrawMatchesFlags_DEFAULT,
            )

            _, buf_m = cv2.imencode('.jpg', viz_matches)
            self.visualization_matches = base64.b64encode(buf_m).decode('utf-8')

        except Exception as e:
            self.visualization_matches = None
            print(f"[DrawMatches] Error: {str(e)}")

        return build_response_draw_matches(context=self)


if "__main__" == __name__:
    Executor(sys.argv[1]).run()