import pygame
import math
from environment.track import Track

from training.trainer import Trainer
from environment.car import Car
from environment.sensors import Sensor


pygame.init()

# --------------------------------
# 1. Window Configuration
# --------------------------------

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption(
    "NeuroDriveAI - Racing Simulator"
)

clock = pygame.time.Clock()
FPS = 60

# Colors
GRASS = (34, 139, 34)
ROAD = (70, 70, 70)
WHITE = (255, 255, 255)

# --------------------------------
# 2. Track Configuration
# --------------------------------

CENTER_X = 500
CENTER_Y = 350

RADIUS_X = 330
RADIUS_Y = 250

ROAD_WIDTH = 150

outer_points = []
inner_points = []
center_points = []


# --------------------------------
# 3. Create Training Engine
# --------------------------------

trainer = Trainer(
    population_size=20,
    input_size=5
)
track = Track()

driver_index = 0

brain = trainer.population.networks[driver_index]

car = Car(150, 500)

sensor = Sensor(car, track)

print("Total AI Drivers:", len(trainer.population.networks))
print("Currently Testing: AI Driver 1")


# --------------------------------
# 4. Track Collision Detection
# --------------------------------



def is_on_track(car):
    return track.is_on_track(car.x, car.y)


# --------------------------------
# 5. Generate Track Geometry
# --------------------------------

for angle in range(360):

    radians = math.radians(angle)

    cos_a = math.cos(radians)
    sin_a = math.sin(radians)

    outer_x = CENTER_X + (RADIUS_X + ROAD_WIDTH / 2) * cos_a
    outer_y = CENTER_Y + (RADIUS_Y + ROAD_WIDTH / 2) * sin_a

    inner_x = CENTER_X + (RADIUS_X - ROAD_WIDTH / 2) * cos_a
    inner_y = CENTER_Y + (RADIUS_Y - ROAD_WIDTH / 2) * sin_a

    center_x = CENTER_X + RADIUS_X * cos_a
    center_y = CENTER_Y + RADIUS_Y * sin_a

    outer_points.append((int(outer_x), int(outer_y)))
    inner_points.append((int(inner_x), int(inner_y)))
    center_points.append((int(center_x), int(center_y)))


# --------------------------------
# 6. Training Variables
# --------------------------------

total_distance = 0
survival_time = 0
lap_count = 0

driver_results = []

driver_active = True

max_survival_time = 20


# --------------------------------
# 7. Main Game Loop
# --------------------------------

running = True

while running:

    # --------------------------------
    # A. Event Handling
    # --------------------------------

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # --------------------------------
    # B. Survival Time
    # --------------------------------

    if driver_active:

        survival_time += 1 / FPS

        # Check maximum survival time
        if survival_time >= max_survival_time:

            driver_active = False

            print(
                "AI Driver",
                driver_index + 1,
                "Finished!"
            )

            print("Distance:", round(total_distance, 2))
            print("Survival Time:", round(survival_time, 2))
            print("Laps:", lap_count)

            driver_results.append({
                "distance": total_distance,
                "survival_time": survival_time,
                "laps": lap_count
            })

    # --------------------------------
    # C. Active Driver Processing
    # --------------------------------

    if driver_active:

        # Generate sensor readings
        sensor.generate_rays()

        sensor.detect_distance()

        sensor_inputs = sensor.get_normalized_readings()

        # Neural Network prediction
        predictions = brain.forward(sensor_inputs)

        steering = predictions[0]
        throttle = predictions[1]

        # Store previous position
        previous_x = car.x
        previous_y = car.y

        # AI controls car
        car.move_ai(steering, throttle)

        # Collision detection
        if not is_on_track(car):

            # Restore previous position
            car.x = previous_x
            car.y = previous_y

            car.speed = 0

            driver_active = False

            print(
                "AI Driver",
                driver_index + 1,
                "Crashed!"
            )

            print("Distance:", round(total_distance, 2))
            print("Survival Time:", round(survival_time, 2))
            print("Laps:", lap_count)

            # Save result only once
            driver_results.append({
                "distance": total_distance,
                "survival_time": survival_time,
                "laps": lap_count
            })

        # Calculate distance travelled
        frame_distance = math.sqrt(
            (car.x - previous_x) ** 2 +
            (car.y - previous_y) ** 2
        )

        total_distance += frame_distance

        # Lap detection
        if (
            previous_y < 500 <= car.y
            and 95 <= car.x <= 205
        ):

            lap_count += 1

            print("Lap Completed:", lap_count)

    # --------------------------------
    # D. Switch to Next AI Driver
    # --------------------------------

    if not driver_active:

        driver_index += 1

        if driver_index < len(trainer.population.networks):

            # Select next AI brain
            brain = trainer.population.networks[driver_index]

            # Reset car
            car.reset()

            # Create fresh sensor
            sensor = Sensor(car, track)

            # Reset performance metrics
            total_distance = 0
            survival_time = 0
            lap_count = 0

            # Activate next driver
            driver_active = True

            print(
                "\nTesting AI Driver:",
                driver_index + 1
            )

        else:

            print("\n-----------------------------")
            print(f"GENERATION {trainer.generation} EVALUATION COMPLETE!")
            print("-----------------------------")

            print("Total Drivers:", len(driver_results))

            # Step 1: Calculate Fitness
            fitness_scores = trainer.evaluate_population(driver_results)

            print("\nFitness Scores")
            print("---------------------------")

            for i, score in enumerate(fitness_scores):
                print(f"AI Driver {i + 1}: {score:.2f}")

            # Step 2: Find Best Driver
            best_index = trainer.ga.select_best(fitness_scores)

            print("\nBest AI Driver:", best_index + 1)
            print("Best Fitness:", fitness_scores[best_index])

            # Step 3: Create Next Generation
            trainer.evolve()

            # Step 4: Reset Driver Index
            driver_index = 0

            # Step 5: Load First AI Brain
            brain = trainer.population.networks[driver_index]

            # Step 6: Reset Car and Sensor
            car.reset()
            sensor = Sensor(car, track)

            # Step 7: Reset Performance Metrics
            total_distance = 0
            survival_time = 0
            lap_count = 0

            # Clear Previous Generation Results
            driver_results = []

            # Step 8: Start Next Generation
            driver_active = True

            print(f"\nStarting Generation {trainer.generation}...")

    # --------------------------------
    # E. Draw Track
    # --------------------------------

    screen.fill(GRASS)

    track.draw(screen)

   

    # --------------------------------
    # F. Draw Sensor Rays
    # --------------------------------

    for ray, hit_point in zip(
        sensor.rays,
        sensor.hit_points
    ):

        start_point = ray[0]

        pygame.draw.line(
            screen,
            (255, 255, 0),
            (int(start_point[0]), int(start_point[1])),
            (int(hit_point[0]), int(hit_point[1])),
            2
        )

        pygame.draw.circle(
            screen,
            (255, 0, 0),
            (int(hit_point[0]), int(hit_point[1])),
            5
        )

    # --------------------------------
    # G. Draw Car
    # --------------------------------

    car.draw(screen)

    # --------------------------------
    # H. Display Information
    # --------------------------------

    font = pygame.font.SysFont("Arial", 25)

    speed_text = font.render(
        f"Speed: {abs(car.speed):.2f}",
        True,
        WHITE
    )

    screen.blit(speed_text, (20, 20))

    distance_text = font.render(
        f"Distance: {total_distance:.2f} px",
        True,
        WHITE
    )

    screen.blit(distance_text, (20, 50))

    lap_text = font.render(
        f"Laps: {lap_count}",
        True,
        WHITE
    )

    screen.blit(lap_text, (20, 80))

    driver_text = font.render(
        f"AI Driver: {min(driver_index + 1, len(trainer.population.networks))}/20",
        True,
        WHITE
    )

    screen.blit(driver_text, (20, 110))

    # Sensor distances
    font = pygame.font.SysFont("Arial", 20)

    for i, distance in enumerate(sensor.distances):

        sensor_text = font.render(
            f"Sensor {i + 1}: {distance:.0f}",
            True,
            (255, 255, 0)
        )

        screen.blit(
            sensor_text,
            (20, 150 + i * 30)
        )

    # --------------------------------
    # I. Update Display
    # --------------------------------

    pygame.display.update()

    clock.tick(FPS)


# --------------------------------
# 8. Close Pygame
# --------------------------------

pygame.quit()
