import pygame
import pandas as pd
from consts import *
from screen import Screen
from soldier import Soldier
from game_field import GameField
from database import Database
from guard import Guard
from pynput import keyboard
import keyboard
import time


clock = pygame.time.Clock()


def main():
    database = Database()
    key_pressed = None
    key_press_time = 0

    screen = Screen()
    field = GameField()
    soldier = Soldier()
    guard = Guard()


    show_mines = False
    mines_timer = 0
    is_game_over = False
    message = ""
    message_color = WHITE
    is_running = True

    while is_running:
        guard.move_guard()

        current_time = pygame.time.get_ticks()

        if show_mines:
            if current_time - mines_timer >= 1000:
                show_mines = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            if event.type == pygame.KEYDOWN:
                if is_game_over == False:
                    if show_mines == False:
                        if event.key == pygame.K_UP:
                            soldier.move(-1, 0)
                        elif event.key == pygame.K_DOWN:
                            soldier.move(1, 0)
                        elif event.key == pygame.K_LEFT:
                            soldier.move(0, -1)
                        elif event.key == pygame.K_RIGHT:
                            soldier.move(0, 1)
                        # identifying key events of movements and making them

                    if event.key == pygame.K_RETURN:
                        show_mines = True
                        mines_timer = current_time
                    # identifying key events of return to know to turn on the night mode

                    if pygame.K_1 <= event.key and event.key <= pygame.K_9:
                        key_pressed = event.key - pygame.K_0
                        key_press_time = current_time
                    # identifying key events of numbers that used to save or load based on the next if

            if event.type == pygame.KEYUP:
                if pygame.K_1 <= event.key and event.key <= pygame.K_9:
                    releasedKey = event.key - pygame.K_0

                    if releasedKey == key_pressed:
                        press_duration = current_time - key_press_time
                        if press_duration <= 1000:
                            database.save(releasedKey, soldier.row, soldier.col, field.landmines, field.bushes)
                            screen.draw_message("Game Saved!", WHITE)
                            screen.update()
                            pygame.time.wait(1000)

                        else:
                            loaded_data = database.load(releasedKey)
                            if loaded_data != None:
                                soldier.row = loaded_data[0]
                                soldier.col = loaded_data[1]
                                field.landmines = loaded_data[2]
                                field.bushes = loaded_data[3]
                                field.update_from_load()
                                screen.draw_message("Game Loaded!", WHITE)
                                screen.update()
                                pygame.time.wait(1000)
                            else:
                                screen.draw_message("No Game Saved Here", WHITE)
                                screen.update()
                                pygame.time.wait(1000)

                        key_pressed = None
            # identifying the end of key events and checking what to do next(save/load, or nothing)

        if is_game_over == False:
            feet_cells = soldier.get_feet_cells()
            body_cells = soldier.get_body_cells()

            if field.check_mine(feet_cells):
                is_game_over = True
                message = "You Lost!"
                message_color = RED
            elif field.check_flag(body_cells):
                is_game_over = True
                message = "You Won!"
                message_color = WHITE
        # checking events that can end the game

        screen.clear()

        if show_mines:
            screen.draw_grid()
            screen.draw_landmines(field.landmines)
            screen.draw_soldier_nigth(soldier.row, soldier.col)
        else:
            screen.draw_bushes(field.bushes)
            screen.draw_flag(field.flag_row, field.flag_col)
            screen.draw_soldier(soldier.row, soldier.col)
            screen.draw_guardian(guard.row, guard.col)
            screen.draw_welcome_message()
        # showing the game board

        if is_game_over:
            screen.draw_message(message, message_color)
            screen.update()
            pygame.time.wait(3000)
            is_running = False
        # waiting 3 seconds to end the game
        else:
            screen.update()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()