import pygame
import math


class Sensor:

    def __init__(self, car, track):

        # Reference to the car
        self.car = car
        self.track = track

        # Sensor configuration
        self.ray_count = 5
        self.ray_length = 200

        # Store sensor rays
        self.rays = []

        # Store detected distances
        self.distances = []

        self.hit_points = []
    def generate_rays(self):

        self.rays = []

        # Five sensor angles
        sensor_angles = [-90, -45, 0, 45, 90]

        for angle in sensor_angles:

            # Convert angle into radians
            radians = math.radians(self.car.angle + angle)

            # Starting position
            start_x = self.car.x
            start_y = self.car.y

            # Calculate endpoint
            end_x = start_x + self.ray_length * math.cos(radians)
            end_y = start_y - self.ray_length * math.sin(radians)

            # Store ray
            self.rays.append(
                ((start_x, start_y), (end_x, end_y))
            )

    def is_on_track(self, x, y):

        return self.track.is_on_track(x, y)
    
    def detect_distance(self):

        self.distances = []
        self.hit_points = []

        for start, end in self.rays:

            distance = 0
            hit_point = end

            for step in range(self.ray_length):

                x = start[0] + (end[0] - start[0]) * step / self.ray_length
                y = start[1] + (end[1] - start[1]) * step / self.ray_length

                if not self.is_on_track(x, y):

                    hit_point = (x, y)
                    break

                distance += 1

            self.distances.append(distance)
            self.hit_points.append(hit_point)

    def get_normalized_readings(self):

        normalized = []

        for distance in self.distances:

            value = distance / self.ray_length

            normalized.append(value)

        return normalized