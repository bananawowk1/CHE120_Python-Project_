
#<<<<<<< HEAD
#=======
#Sookyum Kim(SK), Sienna Park(SP), Preetendra Behura (PB), and Atakan AKTAS(AA)
#PB mainly worked on this file, AA editted to connect with the main.py

# math is used for aiming bullets; random chooses attack positions and delays.
import math

#PREETENDRA BEHURA

import random

import pygame


# Player damage increases by 25% for each electron collected during the turn PB
def calculate_attack_damage(base_damage, stored_electrons):
    """Increase the player's damage based on collected electrons."""
    multiplier = 1 + (0.25 * stored_electrons)
    return round(base_damage * multiplier)


# Creating Electrons and Bullets PB
def create_bullet(x, y, vx, vy, color="red", radius=5):
    """Create a bullet and its movement and drawing settings. -- PB"""
    return {
        "x": x,
        "y": y,
        "vx": vx,
        "vy": vy,
        "color": color,
        "radius": radius
    }


def create_electron(x, y): #PB
    """Create an electron at the given position."""
    radius = 9
    return {
        "x": x,
        "y": y,
        "radius": radius,
        "collected": False,
        "visible": False,
        "hitbox": pygame.Rect(
            x - radius,
            y - radius,
            radius * 2,
            radius * 2
        )
    }


def initialize_boss_attack(battle_box=None):
    """Set up for the boss attacks"""
    if battle_box is None:
        battle_box = pygame.Rect(150, 150, 500, 300)
    else:
        battle_box = battle_box.copy()

    lattice_columns = max(1, battle_box.width // 32)
    lattice_gap_columns = min(3, lattice_columns)

    return {
        # Attack Settings / State of attacks #PB.
        "battle_box": battle_box,
        "bullets": [],
        "spawn_timer": 0,
        "spawn_interval": 0.75,
        "fast_spawn_interval": 0.25,
        "lattice_spawn_interval": 1.25,
        "attack_styles": ["lattice", "rain", "rain_sweep", "flood"],
        "attack_index": 0,
        "attack_style": "lattice",
        "attack_duration": 10,
        "attack_timer": 0,
        "attack_finished": False,

        # Lattice attacks properties -PB.
        "lattice_columns": lattice_columns,
        "lattice_gap_columns": lattice_gap_columns,
        "lattice_wave_limit": 5,
        "lattice_waves": 0,
        "lattice_created": False,
        "gap_start": random.randint(
            0,
            lattice_columns - lattice_gap_columns
        ),
        "lattice_electron_x": battle_box.centerx,

        # Flood properties -PB.
        "flood_height": 0,
        "flood_max_height": int(battle_box.height * 0.7),
        "flood_fill_per_drop": 18,
        "flood_damage_timer": 0,
        "flood_spawn_timer": 0,
        "flood_warning_timer": 0,
        "flood_warning_interval": 0.25,
        "flood_warning_duration": 0.5,
        "flood_warning_active": False,
        "flood_warning_x": battle_box.centerx,
        "flood_drop_radius": 12,

        # Invincibility frames for player
        "electron": create_electron(0, 0),
        "electrons_collected": 0,
        "cation_charge": 2,
        "electron_spawn_timer": 0,
        "electron_spawn_interval": random.uniform(1.5, 3.0),
        "invincibility_duration": 1.0,
        "invincibility_timer": 0
    }


# The lattice can choose a new safe lane after each wave. -PB
def random_lattice_gap(state):
    """Choose a safe gap that fits inside the lattice."""
    return random.randint(0, state["lattice_columns"] - state["lattice_gap_columns"])


def bullet_hits_player(bullet, player_hitbox):
    """Checks bullet collision to players hitbox"""
    # Find the point on the player's hitbox nearest to the bullet. -PB
    closest_x = max(player_hitbox.left, min(bullet["x"], player_hitbox.right)) 
    closest_y = max(player_hitbox.top, min(bullet["y"], player_hitbox.bottom))
    dx = bullet["x"] - closest_x
    dy = bullet["y"] - closest_y
    return dx * dx + dy * dy <= bullet["radius"] * bullet["radius"] #Checks if player is inside of bullet - PB


# Attack pattern  create bullets and add them to the shared list. -PB
def spawn_rain(state):
    """Spawn two falling raindrops at different horizontal positions -PB"""
    box = state["battle_box"]
    x_positions = random.sample(range(box.left + 10, box.right - 10),2) #Creating random bullet patterns from the top of box - PB
    for x in x_positions:
        state["bullets"].append(create_bullet(
            x, box.top + 5, 0, 280, color=(120, 200, 255)
        ))


def spawn_lattice(state):
    """Create wall of falling bullets leaving the safe gap open. -PB"""
    if state["lattice_created"]:        #Checks if a lattice has been created yet -PB
        return
    if state["lattice_waves"] >= state["lattice_wave_limit"]: #Makes sure lattice waves don't go above 5 -PB
        return

    box = state["battle_box"]
    gap_start = state["gap_start"]
    gap_width = state["lattice_gap_columns"]
    gap_center_x = box.left + gap_start * 32 + gap_width * 16
    state["lattice_electron_x"] = gap_center_x

    electron = state["electron"]    #Makes the electron visible during the attack
    if electron["visible"] and not electron["collected"]:
        electron["x"] = gap_center_x
        electron["y"] = box.bottom - 40
        electron["hitbox"].center = (electron["x"], electron["y"])

    bullet_speed = 300      #Config for speed of bullets- PB
    for column in range(state["lattice_columns"]):
        in_gap = gap_start <= column < gap_start + gap_width
        if not in_gap:
            bullet_x = box.left + column * 32 + 16
            state["bullets"].append(create_bullet(
                bullet_x,
                box.top + 5,
                0,
                bullet_speed,
                color="orange"
            ))

    state["lattice_created"] = True
    state["lattice_waves"] += 1


def update_flood_warning(state, dt):    #Warns the player for where the bullet is gonna come from, this is to prevent the bullet from spawning on the player during later stages of the attack - PB
    if state["flood_warning_active"]:
        state["flood_warning_timer"] += dt
        if state["flood_warning_timer"] >= state["flood_warning_duration"]:
            box = state["battle_box"]
            radius = state["flood_drop_radius"]
            state["bullets"].append(create_bullet(
                state["flood_warning_x"],
                box.top + radius,
                0,
                240,
                color=(100, 190, 255),
                radius=radius
            ))
            state["flood_warning_active"] = False
            state["flood_warning_timer"] = 0
            state["flood_spawn_timer"] = 0
    else:
        state["flood_spawn_timer"] += dt
        if state["flood_spawn_timer"] >= state["flood_warning_interval"]:
            box = state["battle_box"]
            radius = state["flood_drop_radius"]
            state["flood_warning_x"] = random.randint(
                box.left + radius,
                box.right - radius
            )
            state["flood_warning_active"] = True
            state["flood_warning_timer"] = 0


def update_boss_spawning(state, dt):
    """Create bullets while the current attack is active"""
    # Lattice lasts for five waves the other attacks use a time limit - PB.
    can_spawn = not state["attack_finished"] and (
        state["attack_timer"] < state["attack_duration"]
        or state["attack_style"] == "lattice"
    )
    if not can_spawn:
        return False

    box = state["battle_box"]
    style = state["attack_style"]

    if style == "flood":
        update_flood_warning(state, dt)
        return True

    # Each attack style has delay between bullet spawns -PB.
    state["spawn_timer"] += dt
    if style == "lattice":
        interval = state["lattice_spawn_interval"]
    elif style == "rain":
        interval = state["fast_spawn_interval"]
    else:
        interval = state["spawn_interval"]

    if state["spawn_timer"] < interval:
        return True

    state["spawn_timer"] = 0

    if style == "rain":
        spawn_rain(state)
    elif style == "rain_sweep":
        rain_x = random.randint(box.left + 10, box.right - 10)  #Chooses random values around the box to spawn bullets -PB
        sweep_y = random.randint(box.top + 10, box.bottom - 10)
        state["bullets"].append(create_bullet(rain_x, box.top + 5, 0, 280, color=(120, 200, 255)))
        state["bullets"].append(create_bullet(box.left + 5, sweep_y, 280, 0, color=(120, 200, 255)))
    elif style == "lattice":
        spawn_lattice(state)

    return True


def update_random_electrons(state, dt, can_spawn):
    """Spawn electron during rain and rain-sweep attacks"""
    style = state["attack_style"]
    if style not in ("rain", "rain_sweep") or not can_spawn:
        return
    if state["cation_charge"] <= 0:
        return

    electron = state["electron"]
    if electron["visible"] and not electron["collected"]:
        state["electron_spawn_timer"] = 0
        return

    state["electron_spawn_timer"] += dt
    if state["electron_spawn_timer"] >= state["electron_spawn_interval"]:
        box = state["battle_box"]
        radius = electron["radius"]
        x = random.randint(box.left + radius, box.right - radius)
        y = random.randint(box.top + radius, box.bottom - radius)
        state["electron"] = create_electron(x, y)
        state["electron"]["visible"] = True
        state["electron_spawn_timer"] = 0
        state["electron_spawn_interval"] = random.uniform(1.5, 3.0)


def finish_timed_attack(state):
    """Stop attacks when timer is done"""
    if (
        state["attack_style"] != "lattice"
        and state["attack_timer"] >= state["attack_duration"]
        and not state["attack_finished"]
    ):
        state["bullets"].clear()
        state["attack_finished"] = True
        state["flood_warning_active"] = False
        state["flood_warning_timer"] = 0


def update_flood_damage(state, dt, player_hitbox):
    """Return 10 damage when the player has touched water for half a second."""
    box = state["battle_box"]
    flood_rect = pygame.Rect(
        box.left,
        box.bottom - state["flood_height"],
        box.width,
        state["flood_height"]
    )
    touching_water = (
        state["attack_style"] == "flood"
        and not state["attack_finished"]
        and player_hitbox.colliderect(flood_rect)
    )
    if not touching_water:
        state["flood_damage_timer"] = 0
        return 0

    state["flood_damage_timer"] += dt
    if state["flood_damage_timer"] < 0.5:
        return 0

    state["flood_damage_timer"] = 0
    if state["invincibility_timer"] == 0:
        state["invincibility_timer"] = state["invincibility_duration"]
        return 10
    return 0


def remove_bullets_and_fill_water(state, hit_bullets):
    """Remove hit/off-screen bullets and let flood drops raise the water."""
    box = state["battle_box"]
    remaining_bullets = []

    for bullet in state["bullets"]:
        if bullet in hit_bullets:
            continue

        reached_water = (
            state["attack_style"] == "flood"
            and bullet["y"] + bullet["radius"]
            >= box.bottom - state["flood_height"]
        )
        if reached_water:
            state["flood_height"] = min(
                state["flood_max_height"],
                state["flood_height"] + state["flood_fill_per_drop"]
            )
            continue

        inside_box = (
            bullet["x"] >= box.left - bullet["radius"]
            and bullet["x"] <= box.right + bullet["radius"]
            and bullet["y"] >= box.top - bullet["radius"]
            and bullet["y"] <= box.bottom + bullet["radius"]
        )
        if inside_box:
            remaining_bullets.append(bullet)

    state["bullets"] = remaining_bullets


def update_lattice_progress(state):
    """start the next wave after the bullets clear."""
    if state["attack_style"] != "lattice":
        return
    if not state["lattice_created"] or state["bullets"]:
        return

    electron = state["electron"]
    if state["cation_charge"] > 0 and (
        not electron["visible"] or electron["collected"]
    ):
        box = state["battle_box"]
        state["electron"] = create_electron(
            state["lattice_electron_x"],
            box.bottom - 40
        )
        state["electron"]["visible"] = True

    if state["lattice_waves"] < state["lattice_wave_limit"]:
        state["gap_start"] = random_lattice_gap(state)
        state["lattice_created"] = False
        state["spawn_timer"] = 0
    else:
        state["attack_finished"] = True


def spawn_end_of_attack_electron(state):
    """optional electron after attacks"""
    style = state["attack_style"]
    if style in ("lattice", "rain", "rain_sweep"):
        return
    if not state["attack_finished"] or state["cation_charge"] <= 0:
        return

    electron = state["electron"]
    if not electron["visible"] and not electron["collected"]:
        box = state["battle_box"]
        state["electron"] = create_electron(box.centerx, box.top + 30)
        state["electron"]["visible"] = True


def update_boss_attack(state, dt, player_hitbox):
    """Update attack state and returns damage to player"""
    # Update timers and keep the player inside the battle box -PB.
    state["attack_timer"] += dt
    state["invincibility_timer"] = max(
        0,
        state["invincibility_timer"] - dt
    )
    player_hitbox.clamp_ip(state["battle_box"])

    # Spawn attacks and pickups, then stop timed attacks if their time is up -PB.
    can_spawn = update_boss_spawning(state, dt)
    update_random_electrons(state, dt, can_spawn)
    finish_timed_attack(state)

    # Move bullets and check whether any of them hit the player -PB.
    for bullet in state["bullets"]:
        bullet["x"] += bullet["vx"] * dt
        bullet["y"] += bullet["vy"] * dt

    hit_bullets = [
        bullet for bullet in state["bullets"]
        if bullet_hits_player(bullet, player_hitbox)
    ]

    # Apply damage only when invincibility frames are not active. -PB
    damage = update_flood_damage(state, dt, player_hitbox)
    if hit_bullets and state["invincibility_timer"] == 0:
        damage += 10 * len(hit_bullets)
        state["invincibility_timer"] = state["invincibility_duration"]

    # Remove bullets that hit or left the arena, and raise the flood if needed. -PB
    remove_bullets_and_fill_water(state, hit_bullets)

    # Collect an electron if the player touches its hitbox. -PB
    electron = state["electron"]
    if (
        electron["visible"]
        and not electron["collected"]
        and player_hitbox.colliderect(electron["hitbox"])
    ):
        electron["collected"] = True
        state["electrons_collected"] += 1
        if state["cation_charge"] > 0:
            state["cation_charge"] -= 1

    # See whether the next lattice wave can start or the attack is finished. -PB
    update_lattice_progress(state)
    spawn_end_of_attack_electron(state)
    return damage


#<<<<<<< HEAD
def draw_boss_attack(state, screen):
    """Draw attack effects on the screen provided by the main game"""
#=======
def draw_boss_attack(state, screen, pickup_image=None):
    """Draw attack effects on the screen provided by the main game."""
#>>>>>>> ce4ef9b487e85027bfa076013d4affe724cafe69
    box = state["battle_box"]
    # Clip the effects to the arena without changing the caller's clip region
    previous_clip = screen.get_clip()
    screen.set_clip(box)

    # Draw the filled water pool while the flood attack is active -PB
    if (
        state["attack_style"] == "flood"
        and not state["attack_finished"]
        and state["flood_height"] > 0
    ):
        flood_rect = pygame.Rect(
            box.left,
            box.bottom - state["flood_height"],
            box.width,
            state["flood_height"]
        )
        pygame.draw.rect(screen, (50, 130, 220), flood_rect)

    # Mark where the next flood drop is about to fall. -PB
    if state["attack_style"] == "flood" and state["flood_warning_active"]:
        x = state["flood_warning_x"]
        pygame.draw.line(
            screen,
            (255, 190, 80),
            (x, box.top + 2),
            (x, box.top + 26),
            3
        )
        pygame.draw.circle(
            screen,
            (255, 190, 80),
            (x, box.top + 14),
            16,
            2
        )

    # Outline the safe opening while a lattice wave is being prepared. -PB
    if state["attack_style"] == "lattice" and not state["lattice_created"]:
        gap_left = box.left + state["gap_start"] * 32
        gap_rect = pygame.Rect(
            gap_left,
            box.top,
            state["lattice_gap_columns"] * 32,
            box.height
        )
        pygame.draw.rect(screen, (100, 255, 150), gap_rect, 2)

    # Draw bullets and any visible electron on top of the attack area. -PB
    for bullet in state["bullets"]:
        pygame.draw.circle(
            screen,
            bullet["color"],
            (int(bullet["x"]), int(bullet["y"])),
            bullet["radius"]
        )

    electron = state["electron"]
    if electron["visible"] and not electron["collected"]:
        # Use the group's Cl2 artwork for the collectible.
        if pickup_image is None:
            pygame.draw.circle(screen, (100, 255, 150), (electron["x"], electron["y"]), electron["radius"])
        else:
            image = pygame.transform.scale(pickup_image, (24, 24))
            screen.blit(image, image.get_rect(center=(electron["x"], electron["y"])))

    # Restore the main game's clipping before drawing the arena border.
    screen.set_clip(previous_clip)
    pygame.draw.rect(screen, (255, 255, 255), box, 2)


def player_is_invincible(state):
    """Tell the main game whether the player should flash."""
    return state["invincibility_timer"] > 0


def start_next_attack(state, base_damage=20):
    """Advance the attack cycle after the player turn and return attack damage"""
    if not state["attack_finished"]:
        raise RuntimeError("The current boss attack has not finished.")

    # Use collected electrons for the player's attack
    damage = calculate_attack_damage(
        base_damage,
        state["electrons_collected"]
    )
    state["electrons_collected"] = 0
    state["cation_charge"] = 2

    # Move to the next attack style
    state["attack_index"] = (
        state["attack_index"] + 1
    ) % len(state["attack_styles"])
    state["attack_style"] = state["attack_styles"][state["attack_index"]]
    state["attack_timer"] = 0
    state["attack_finished"] = False
    state["bullets"].clear()
    state["spawn_timer"] = 0

    # Resets lattice progress 
    state["lattice_waves"] = 0
    state["lattice_created"] = False
    state["gap_start"] = random_lattice_gap(state)
    state["lattice_electron_x"] = state["battle_box"].centerx

    # Clears the flood 
    state["flood_height"] = 0
    state["flood_damage_timer"] = 0
    state["flood_spawn_timer"] = 0
    state["flood_warning_timer"] = 0
    state["flood_warning_active"] = False

    # Start the next turn with a new electron.
    state["electron"] = create_electron(0, 0)
    state["electron_spawn_timer"] = 0
    state["electron_spawn_interval"] = random.uniform(1.5, 3.0)
    return damage


if __name__ == "__main__":
    
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)

    boss = initialize_boss_attack()
    player_hitbox = pygame.Rect(310, 230, 20, 20)
    player_hp = 100
    running = True

    while running:
        # dt makes movement and timers consistent at different frame rates.
        dt = clock.tick(60) / 1000

        # Space starts the next attack (represents player attack).
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if boss["attack_finished"]:
                    print("Player attack damage:", start_next_attack(boss))

        # Move the preview hitbox with the arrow keys.
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_hitbox.x -= 4
        if keys[pygame.K_RIGHT]:
            player_hitbox.x += 4
        if keys[pygame.K_UP]:
            player_hitbox.y -= 4
        if keys[pygame.K_DOWN]:
            player_hitbox.y += 4

        # Update attacks and apply any returned damage to preview health.
        damage = update_boss_attack(boss, dt, player_hitbox)
        player_hp = max(0, player_hp - damage)

        # Draw the background, boss attack, and test player hitbox.
        screen.fill((0, 0, 0))
        draw_boss_attack(boss, screen)

        player_color = (255, 255, 255)
        # Flash the hitbox green during invincibility frames.
        flashing = (
            player_is_invincible(boss)
            and int(boss["invincibility_timer"] * 10) % 2 == 0
        )
        if flashing:
            player_color = (100, 255, 150)
        pygame.draw.rect(screen, player_color, player_hitbox, 2)

        health_text = font.render(
            f"Player HP: {player_hp}",
            True,
            (255, 255, 255)
        )
        screen.blit(health_text, (10, 10))
        pygame.display.flip()

    pygame.quit()
