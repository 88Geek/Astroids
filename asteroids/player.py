import pygame
from constants import (
    PLAYER_RADIUS,
    LINE_WIDTH,
    PLAYER_TURN_SPEED,
    PLAYER_SPEED,
    PLAYER_SHOOT_SPEED,
    PLAYER_SHOOT_COOLDOWN,
)
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    containers = ()

    def __init__(self, x: float, y: float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = (
            pygame.Vector2(0, 1).rotate(self.rotation + 90)
            * self.radius
            / 1.5
        )

        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right

        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(
            screen,
            "white",
            self.triangle(),
            LINE_WIDTH,
        )

    def update(self, dt: float):
        self.shot_timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE] and self.shot_timer <= 0:
            self.shoot()

        if keys[pygame.K_a]:
            self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(-dt)

    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        movement = rotated_vector * PLAYER_SPEED * dt
        self.position += movement

    def shoot(self):
        shot = Shot(self.position.x, self.position.y)

        shot.velocity = (
                pygame.Vector2(0, 1)
                .rotate(self.rotation)
                * PLAYER_SHOOT_SPEED
        )

        self.shot_timer = PLAYER_SHOOT_COOLDOWN