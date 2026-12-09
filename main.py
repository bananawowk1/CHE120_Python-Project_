#Sookyum Kim(SK), Sienna Park(SP), Preetendra Behura (PB), and Atakan AKTAS(AA)
#AA mainly worked on this file, SP and SK setted up the basis
# [AA] Import the modules needed to run the complete game.
import pygame
from setting import screen, clock
import player
import enemy
import ui
# [AA] Use shared screen and clock settings for all game modules.
# One game loop controls all phases and shared health values.
pygame.display.set_caption('Unstable')
box = pygame.Rect(200, 300, 400, 230)
player_img = player.player_img
player_rect = player.player_rect
bar = player.rect_box
drop_img = player.waterdrop_img
drop = player.waterdrop_rect
fire = player.fire_rect
# [AA] Reset the game state before starting a new game.
def reset_game():
    player_rect.center = box.center
    player.reset_waterdrop(drop, bar)
    return enemy.initialize_boss_attack(box), 100, 100
# [AA] Initialize the boss, health values and game phase.
    def main():
    boss, player_hp, enemy_hp = reset_game()
    GP = 3
    running = True
    result = None
    result_time = 0
    finished_time = None
    while running: # [AA] Keep the game running and update its state.
        dt = min(clock.tick(60) / 1000, 0.1)
        now = pygame.time.get_ticks()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif GP == 3 and event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                GP = 4
            elif GP == 4 and event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                GP = 0
            elif GP == 1 and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and result is None: #[SK]run player attack phase
                base = player.calculate_damage(fire, drop)
                damage = enemy.start_next_attack(boss, base)
                enemy_hp = max(0, enemy_hp - damage)
                result = f'Damage: {damage}'
                result_time = now
            elif GP in (2, 5) and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if ui.yes_button_rect and ui.yes_button_rect.collidepoint(event.pos):
                    boss, player_hp, enemy_hp = reset_game()
                    result = None
                    finished_time = None
                    GP = 3
                elif ui.no_button_rect and ui.no_button_rect.collidepoint(event.pos):
                    running = False
        if not running: # [AA] Exit the main loop when the game is closed.
            break
        if GP == 0:
            player.move_player(player_rect, box)
            player_hp = max(0, player_hp - enemy.update_boss_attack(boss, dt, player_rect))
            if player_hp == 0:
                GP = 2
            elif boss['attack_finished']:
                if finished_time is None:
                    finished_time = now
                # Give the player a brief chance to collect the final pickup.
                if now - finished_time >= 1500:
                    GP = 1
                    result = None
                    player.reset_waterdrop(drop, bar)
                    finished_time = None
        elif GP == 1:
            if result is None and player.move_waterdrop(drop, bar):
                enemy.start_next_attack(boss, 0)
                result = 'Missed!'
                result_time = now
            if result is not None and now - result_time >= 1000:
                GP = 5 if enemy_hp == 0 else 0
                player_rect.center = box.center
                result = None
        ui.gp_init(2 if GP == 5 else GP, player_hp, enemy_hp)
        if GP == 0:
            enemy.draw_boss_attack(boss, screen, ui.cl2_img)
            if not enemy.player_is_invincible(boss) or now // 100 % 2 == 0:
                screen.blit(player_img, player_rect)
            ui.draw_text(screen, f'Cl2: {boss["electrons_collected"]}  Boss HP: {enemy_hp}', 15, 12+35)
        elif GP == 1:
            screen.blit(player.rect_img, bar)
            # screen.blit(player.fire_img, fire)
            screen.blit(drop_img, drop)
            ui.draw_text(screen, f'Boss HP: {enemy_hp}', 15, 12+35)
            if result is not None:
                ui.draw_text(screen, result, 20, 300)
        elif GP == 5:
            pygame.draw.rect(screen, ui.BLACK, (0, 180, 800, 140))
            ui.draw_text(screen, 'YOU WIN!', 60, 200)
        pygame.display.flip()
    pygame.quit()

if __name__ == '__main__':
    main()
