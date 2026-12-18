from typing import Any
from typing import Literal
import asyncio
# pyrefly: ignore[missing-import]
import pygame
# pyrefly: ignore[missing-import]
import js
import random
import time
# pyrefly: ignore[missing-import]
from pyscript import window
SCREEN_WIDTH = 320 
SCREEN_HEIGHT = 240
scoreFont = pygame.font.Font(None, 36)
countdownFont = pygame.font.Font(None, 50)
for i in range(3, 0, -1):
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.fill((0, 0, 0))
    countdownText = countdownFont.render(str(i), True, (255, 255, 255))
    screen.blit(countdownText, (SCREEN_WIDTH // 2 - countdownText.get_width() // 2, SCREEN_HEIGHT // 2 - countdownText.get_height() // 2))
    pygame.display.flip()
    time.sleep(1)
async def main() -> Any:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    running = True
    width = 50
    height = 50
    rect1 = pygame.Rect(0, 0, width, height)
    rect2 = pygame.Rect(0, 0, width, height)
    rect3 = pygame.Rect(0, 0, width, height)
    rect4 = pygame.Rect(0, 0, width, height)
    rect1.center = (SCREEN_WIDTH // 4, SCREEN_HEIGHT // 2)
    rect2.center = ((SCREEN_WIDTH // 2) + SCREEN_WIDTH // 4, SCREEN_HEIGHT // 2)
    rect3.center = (SCREEN_WIDTH // 2, (SCREEN_HEIGHT // 2) + SCREEN_HEIGHT // 4)
    rect4.center = (SCREEN_WIDTH // 2, (SCREEN_HEIGHT // 2) - SCREEN_HEIGHT // 4)
    font = pygame.font.Font(None, 36)
    labels = [
        [font.render("A", True, (255, 255, 255)), rect1, (158, 114, 14)],
        [font.render("D", True, (255, 255, 255)), rect2, (195, 38, 46)],
        [font.render("S", True, (255, 255, 255)), rect3, (26, 98, 185)],
        [font.render("W", True, (255, 255, 255)), rect4, (22, 130, 62)],
    ]
    litRect = [
        [font.render("A", True, (255, 255, 255)), rect1, (250, 198, 45)],
        [font.render("D", True, (255, 255, 255)), rect2, (255, 82, 92)],
        [font.render("S", True, (255, 255, 255)), rect3, (72, 168, 255)],
        [font.render("W", True, (255, 255, 255)), rect4, (52, 235, 119)],
    ]
    userTurn = False
    choices: list[str] = ["A", "S", "D", "W"]
    sequence: list[Any] = [random.choice(choices)]
    userSequence: list[Any] = []
    counter = 0
    score = 0
    countdownFont = pygame.font.Font(None, 72)
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and userTurn:
                pressed = {
                    pygame.K_a: ("A", 0),
                    pygame.K_d: ("D", 1),
                    pygame.K_s: ("S", 2),
                    pygame.K_w: ("W", 3),
                }.get(event.key)

                if pressed is None:
                    continue

                letter, tileIndex = pressed

                if letter != sequence[counter]:
                    running = False
                    continue

                _, rect, bright_color = litRect[tileIndex]
                pygame.draw.rect(screen, bright_color, rect)
                label = litRect[tileIndex][0]
                screen.blit(label, label.get_rect(center=rect.center))
                pygame.display.flip()
                await asyncio.sleep(0.25)

                _, rect, normal_color = labels[tileIndex]
                pygame.draw.rect(screen, normal_color, rect)
                label = labels[tileIndex][0]
                screen.blit(label, label.get_rect(center=rect.center))
                pygame.display.flip()

                counter += 1
                if counter == len(sequence):
                    sequence.append(random.choice(choices))
                    counter = 0
                    score += 1
                    userTurn = False
                    await asyncio.sleep(0.5)
        

        screen.fill((0, 0, 0))
        for label, rect, color in labels:
            pygame.draw.rect(screen, color, rect)
        if not userTurn:
            for i in range(len(sequence)):
                if sequence[i] == "A":
                    pygame.draw.rect(screen, litRect[0][2], litRect[0][1])
                elif sequence[i] == "D":
                    pygame.draw.rect(screen, litRect[1][2], litRect[1][1])
                elif sequence[i] == "S":
                    pygame.draw.rect(screen, litRect[2][2], litRect[2][1])
                elif sequence[i] == "W":
                    pygame.draw.rect(screen, litRect[3][2], litRect[3][1])
                for label, rect, color in labels:
                    textRect = label.get_rect(center=rect.center)
                    screen.blit(label, textRect)
                pygame.display.flip()
                await asyncio.sleep(0.5)
                for label, rect, color in labels:
                    pygame.draw.rect(screen, color, rect)
                for label, rect, color in labels:
                    textRect = label.get_rect(center=rect.center)
                    screen.blit(label, textRect)
                pygame.display.flip()
                await asyncio.sleep(0.5)
            userTurn = True
        for label, rect, color in labels:
            textRect = label.get_rect(center=rect.center)
            screen.blit(label, textRect)
        scoreText = scoreFont.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(scoreText, (10, 10))
        pygame.display.flip()
        await asyncio.sleep(0)
    screen.fill((0, 0, 0))
    scoreText = scoreFont.render(f"Final Score: {score}", True, (255, 255, 255))
    screen.blit(scoreText, (SCREEN_WIDTH // 2 - scoreText.get_width() // 2, SCREEN_HEIGHT // 2 - scoreText.get_height() // 2))
    pygame.display.flip()
    await asyncio.sleep(3)
    window.location.reload()

asyncio.run(main())