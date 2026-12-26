import pygame
import math


class Track:

    def __init__(self):

        self.road_width = 110

        # Racing circuit centerline points
        self.points = [
            (150, 550),
            (150, 250),
            (250, 150),
            (450, 150),
            (550, 220),
            (650, 350),
            (820, 350),
            (900, 450),
            (850, 560),
            (700, 600),
            (580, 550),
            (480, 450),
            (330, 450),
            (220, 400),
            (150, 550)
        ]

    # Calculate distance between point and line segment
    def point_to_segment_distance(self, point, start, end):

        px, py = point
        x1, y1 = start
        x2, y2 = end

        dx = x2 - x1
        dy = y2 - y1

        length_squared = dx * dx + dy * dy

        if length_squared == 0:
            return math.dist(point, start)

        t = (
            ((px - x1) * dx + (py - y1) * dy)
            / length_squared
        )

        t = max(0, min(1, t))

        closest_x = x1 + t * dx
        closest_y = y1 + t * dy

        return math.dist(
            point,
            (closest_x, closest_y)
        )

    # Check whether a position is on the road
    def is_on_track(self, x, y):

        minimum_distance = float("inf")

        for i in range(len(self.points) - 1):

            start = self.points[i]
            end = self.points[i + 1]

            distance = self.point_to_segment_distance(
                (x, y),
                start,
                end
            )

            minimum_distance = min(
                minimum_distance,
                distance
            )

        return minimum_distance <= self.road_width / 2

    # Draw racing track
    def draw(self, screen):

        # Road
        pygame.draw.lines(
            screen,
            (70, 70, 70),
            False,
            self.points,
            self.road_width
        )

        # Smooth road corners
        for point in self.points:

            pygame.draw.circle(
                screen,
                (70, 70, 70),
                point,
                self.road_width // 2
            )

        # Center line
        pygame.draw.lines(
            screen,
            (255, 255, 255),
            False,
            self.points,
            2
        )