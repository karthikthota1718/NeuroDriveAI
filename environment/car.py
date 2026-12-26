import pygame
import math


class Car:

    def __init__(self, x, y):

        # Position
        self.x = x
        self.y = y

        # Car dimensions
        self.width = 40
        self.height = 20

        # Appearance
        self.color = (0, 150, 255)

        # Physics
        self.angle = 0
        self.speed = 0
        self.max_speed = 5
        self.acceleration = 0.1
        self.friction = 0.05
        self.rotation_speed = 3

        # Original car surface
        self.original_image = pygame.Surface(
            (self.width, self.height),
            pygame.SRCALPHA
        )

        pygame.draw.polygon(
            self.original_image,
            self.color,
            [
                (40, 10),
                (0, 0),
                (0, 20)
            ]
        )

    def move(self):

        keys = pygame.key.get_pressed()

        # Acceleration
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.speed += self.acceleration

        # Reverse
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.speed -= self.acceleration

        # Speed limits
        self.speed = max(-self.max_speed / 2,
                         min(self.speed, self.max_speed))
        
        # Manual braking
        if keys[pygame.K_SPACE]:

            if self.speed > 0:
                self.speed = max(0, self.speed - 0.2)

            elif self.speed < 0:
                self.speed = min(0, self.speed + 0.2)

        # Natural friction
        else:

            if self.speed > 0:
                self.speed = max(0, self.speed - self.friction)

            elif self.speed < 0:
                self.speed = min(0, self.speed + self.friction)
        # Speed-dependent steering
        if abs(self.speed) > 0.1:

            steering = self.rotation_speed * (abs(self.speed) / self.max_speed)

            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                self.angle += steering

            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                self.angle -= steering

        # Calculate movement
        radians = math.radians(self.angle)

        self.x += self.speed * math.cos(radians)
        self.y -= self.speed * math.sin(radians)

    def move_ai(self, steering, throttle):

        # AI controlled acceleration
        self.speed += throttle * self.acceleration

        # Limit maximum speed
        self.speed = min(self.speed, self.max_speed)

        # Natural friction
        if self.speed > 0:
            self.speed = max(0, self.speed - self.friction)

        # AI controlled steering
        if abs(self.speed) > 0.1:

            steering_amount = (
                self.rotation_speed *
                (abs(self.speed) / self.max_speed)
            )

            self.angle -= steering * steering_amount

        # Calculate movement
        radians = math.radians(self.angle)

        self.x += self.speed * math.cos(radians)

        self.y -= self.speed * math.sin(radians)

    def draw(self, screen):

        rotated_image = pygame.transform.rotate(
            self.original_image,
            self.angle
        )

        rect = rotated_image.get_rect(
            center=(self.x, self.y)
        )

        screen.blit(rotated_image, rect)

    def reset(self):

        # Reset position
        self.x = 150
        self.y = 500

         # Reset physics
        self.speed = 0
        self.angle = 90   