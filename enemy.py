#Sookyum Kim(SK), Sienna Park(SP), Preetendra Behura (PB), and Atakan AKTAS(AA)
#PB mainly worked on this file, AA editted to connect with the main.py

# math is used for aiming bullets; random chooses attack positions and delays.
import math
import random

# Pygame is used for rectangles, collision checks, and drawing.
import pygame


def calculate_attack_damage(base_damage, stored_electrons):
    """Increase player damage by 25% for each electron collected."""
    multiplier = 1 + (0.25 * stored_electrons)
    return round(base_damage * multiplier)  # Return a whole-number damage value.


def create_bullet(x, y, vx, vy, color="red", radius=5):
    """Make one bullet using a dictionary instead of a Bullet class."""
    return {
        "x": x,          # Current horizontal position.
        "y": y,          # Current vertical position.
        "vx": vx,        # Horizontal speed in pixels per second.
        "vy": vy,        # Vertical speed in pixels per second.
        "color": color,  # Pygame color used when drawing it.
        "radius": radius # Also used for drawing and collision size.
    }


def create_electron(x, y):
    """Make one hidden, uncollected electron at the given position."""
    radius = 9
    return {
        "x": x,
        "y": y,
        "radius": radius,
        "collected": False, # Collected electrons are no longer drawn.
        "visible": False,   # Attacks turn this on when the electron appears.
        # This rectangle lets the player's hitbox collect the electron.
        "hitbox": pygame.Rect(
            x - radius,
            y - radius,
            radius * 2,
            radius * 2
        )
    }


def initialize_boss_attack(battle_box=None):
    """Create and return all boss-attack settings and progress."""
    if battle_box is None:
        # Use the same centered box as the standalone preview.
        battle_box = pygame.Rect(150, 150, 500, 300)
    else:
        battle_box = battle_box.copy() # Keep the caller's rectangle unchanged.

    # Lattice columns are 32 pixels wide; the safe gap uses up to 3 columns.
    lattice_columns = max(1, battle_box.width // 32)
    lattice_gap_columns = min(3, lattice_columns)

    return {
        "battle_box": battle_box, # Arena used to contain bullets and player movement.
        "bullets": [], # Active bullets currently moving in the arena.
        "spawn_timer": 0, # Time since the previous regular bullet spawn.
        "spawn_interval": 0.75, # Default delay for rain-sweep and flood.
        "fast_spawn_interval": 0.25, # Faster delay for regular rain.
        "lattice_spawn_interval": 1.25, # Pause between lattice waves.
        "attack_styles": ["lattice", "rain", "rain_sweep", "flood"],
        "attack_index": 0, # Starts the cycle at the first style above.
        "attack_style": "lattice", # Attack being played right now.
        "attack_duration": 10, # Length in seconds for timed attacks.
        "attack_timer": 0, # Time passed in the current boss attack.
        "attack_finished": False, # Main game uses this to switch turns.
        "lattice_columns": lattice_columns, # Number of columns in one wall.
        "lattice_gap_columns": lattice_gap_columns, # Width of the safe gap.
        "lattice_wave_limit": 5, # Number of lattice walls per turn.
        "lattice_waves": 0, # Number of walls already created this turn.
        "lattice_created": False, # True while a lattice wall is falling.
        "gap_start": random.randint( # Pick the first safe-gap location.
            0,
            lattice_columns - lattice_gap_columns
        ),
        "lattice_electron_x": battle_box.centerx, # Safe x-position for a pickup.
        "flood_height": 0, # Current height of the rising water.
        "flood_max_height": int(battle_box.height * 0.7), # Leave room to dodge.
        "flood_fill_per_drop": 18, # How many pixels each landed drop adds.
        "flood_damage_timer": 0, # Time spent touching the water.
        "flood_spawn_timer": 0, # Time until the next flood warning.
        "flood_warning_timer": 0, # Time the current warning has shown.
        "flood_warning_interval": 0.25, # Delay before showing a warning.
        "flood_warning_duration": 0.5, # Warning time before a drop falls.
        "flood_warning_active": False, # Whether a warning marker is visible.
        "flood_warning_x": battle_box.centerx, # X-position the marker warns about.
        "flood_drop_radius": 12, # Larger radius for flood drops.
        "electron": create_electron(0, 0), # Current electron pickup.
        "electrons_collected": 0, # Boosts the next player attack.
        "cation_charge": 2, # Stop offering electrons when charge is gone.
        "electron_spawn_timer": 0, # Time since the last random pickup.
        "electron_spawn_interval": random.uniform(1.5, 3.0), # Random pickup delay.
        "invincibility_duration": 1.0, # Seconds protected after a hit.
        "invincibility_timer": 0 # Time left in the current protection window.
    }


def random_lattice_gap(state):
    """Choose a safe-gap start that fits inside the lattice."""
    return random.randint(
        0,
        state["lattice_columns"] - state["lattice_gap_columns"]
    )


def bullet_hits_player(bullet, player_hitbox):
    """Check circle-versus-rectangle collision for one bullet."""
    # Find the point on the player's rectangle nearest to the bullet.
    closest_x = max(player_hitbox.left, min(bullet["x"], player_hitbox.right))
    closest_y = max(player_hitbox.top, min(bullet["y"], player_hitbox.bottom))
    dx = bullet["x"] - closest_x
    dy = bullet["y"] - closest_y
    # If the distance is smaller than the radius, the bullet touches the player.
    return dx * dx + dy * dy <= bullet["radius"] * bullet["radius"]


def spawn_rain(state):
    """Spawn two falling raindrops at different horizontal positions."""
    box = state["battle_box"]
    x_positions = random.sample(
        range(box.left + 10, box.right - 10),
        2
    )
    for x in x_positions:
        state["bullets"].append(create_bullet(
            x, box.top + 5, 0, 280, color=(120, 200, 255)
        ))


def spawn_lattice(state):
    """Create one wall of falling bullets, leaving the safe gap open."""
    if state["lattice_created"]:
        return
    if state["lattice_waves"] >= state["lattice_wave_limit"]:
        return

    box = state["battle_box"]
    gap_start = state["gap_start"]
    gap_width = state["lattice_gap_columns"]
    gap_center_x = box.left + gap_start * 32 + gap_width * 16
    state["lattice_electron_x"] = gap_center_x # Place the pickup in this gap.

    electron = state["electron"]
    if electron["visible"] and not electron["collected"]:
        electron["x"] = gap_center_x
        electron["y"] = box.bottom - 40
        electron["hitbox"].center = (electron["x"], electron["y"])

    bullet_speed = 300
    for column in range(state["lattice_columns"]):
        # Skip columns inside the gap so the player has a safe route.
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
    state["lattice_waves"] += 1 # Count this wall toward the five-wave limit.


def update_flood_warning(state, dt):
    if state["flood_warning_active"]:
        # Count down the warning before creating the actual falling drop.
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
        # Choose a random drop lane, then show its warning marker.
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
    """Create bullets while the current attack is active."""
    # Lattice ends after its fifth wave; other styles use the time limit.
    can_spawn = not state["attack_finished"] and (
        state["attack_timer"] < state["attack_duration"]
        or state["attack_style"] == "lattice"
    )
    if not can_spawn:
        return False

    box = state["battle_box"]
    style = state["attack_style"]

    if style == "flood":
        # Flood drops get a warning before they are created.
        update_flood_warning(state, dt)
        return True

    state["spawn_timer"] += dt
    # Choose the delay between bullet spawns for this style.
    if style == "lattice":
        interval = state["lattice_spawn_interval"]
    elif style == "rain":
        interval = state["fast_spawn_interval"]
    else:
        interval = state["spawn_interval"]

    if state["spawn_timer"] < interval:
        return True

    state["spawn_timer"] = 0 # Start timing the next spawn.

    # Build the bullets needed for the selected attack.
    if style == "rain":
        spawn_rain(state)
    elif style == "rain_sweep":
        rain_x = random.randint(box.left + 10, box.right - 10)
        sweep_y = random.randint(box.top + 10, box.bottom - 10)
        state["bullets"].append(create_bullet(
            rain_x, box.top + 5, 0, 280, color=(120, 200, 255)
        ))
        state["bullets"].append(create_bullet(
            box.left + 5, sweep_y, 280, 0, color=(120, 200, 255)
        ))
    elif style == "lattice":
        spawn_lattice(state)

    return True


def update_random_electrons(state, dt, can_spawn):
    """Occasionally show an electron during rain and rain-sweep attacks."""
    style = state["attack_style"]
    if style not in ("rain", "rain_sweep") or not can_spawn:
        return
    if state["cation_charge"] <= 0:
        return

    electron = state["electron"]
    if electron["visible"] and not electron["collected"]:
        # Keep one available pickup on screen at a time.
        state["electron_spawn_timer"] = 0
        return

    state["electron_spawn_timer"] += dt
    if state["electron_spawn_timer"] >= state["electron_spawn_interval"]:
        # Put the pickup at a random point inside the battle box.
        box = state["battle_box"]
        radius = electron["radius"]
        x = random.randint(box.left + radius, box.right - radius)
        y = random.randint(box.top + radius, box.bottom - radius)
        state["electron"] = create_electron(x, y)
        state["electron"]["visible"] = True
        state["electron_spawn_timer"] = 0
        state["electron_spawn_interval"] = random.uniform(1.5, 3.0)


def finish_timed_attack(state):
    """Stop timed attacks when their duration runs out."""
    if (
        state["attack_style"] != "lattice"
        and state["attack_timer"] >= state["attack_duration"]
        and not state["attack_finished"]
    ):
        state["bullets"].clear()
        state["attack_finished"] = True
        # Cancel a warning if the flood attack has ended.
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
            # A bullet that hit the player should not hit again.
            continue

        # A flood drop disappears into the pool and raises its surface.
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

    # Keep only bullets that are still inside the arena.
    state["bullets"] = remaining_bullets


def update_lattice_progress(state):
    """Show an electron and start the next wave after the bullets clear."""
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
        # The next wave continues even if the electron was not collected.
        state["gap_start"] = random_lattice_gap(state)
        state["lattice_created"] = False
        state["spawn_timer"] = 0
    else:
        # Finish only after the fifth wave has cleared.
        state["attack_finished"] = True


def spawn_end_of_attack_electron(state):
    """Offer one optional electron after attacks that do not spawn them mid-attack."""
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
    """Update attack state; return damage for the main game to apply to player HP."""
    # Advance timers and keep the player's hitbox inside the arena.
    state["attack_timer"] += dt
    state["invincibility_timer"] = max(
        0,
        state["invincibility_timer"] - dt
    )
    player_hitbox.clamp_ip(state["battle_box"])

    can_spawn = update_boss_spawning(state, dt)
    update_random_electrons(state, dt, can_spawn)
    finish_timed_attack(state)

    # Move every active bullet using this frame's time.
    for bullet in state["bullets"]:
        bullet["x"] += bullet["vx"] * dt
        bullet["y"] += bullet["vy"] * dt

    # Remember which bullets hit so they can be removed below.
    hit_bullets = [
        bullet for bullet in state["bullets"]
        if bullet_hits_player(bullet, player_hitbox)
    ]

    # Flood and bullets share the same invincibility timer.
    damage = update_flood_damage(state, dt, player_hitbox)
    if hit_bullets and state["invincibility_timer"] == 0:
        damage += 10 * len(hit_bullets)
        state["invincibility_timer"] = state["invincibility_duration"]

    remove_bullets_and_fill_water(state, hit_bullets)

    # Collect an electron when the player's rectangle touches it.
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

    update_lattice_progress(state)
    spawn_end_of_attack_electron(state)
    return damage


def draw_boss_attack(state, screen, pickup_image=None):
    """Draw attack effects on the screen provided by the main game."""
    box = state["battle_box"]
    # Clip effects so nothing draws outside the battle box.
    previous_clip = screen.get_clip()
    screen.set_clip(box)

    # Draw the filled water pool while the flood attack is active.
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

    # Mark where the next flood drop is about to fall.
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

    # Outline the safe opening while a lattice wave is being prepared.
    if state["attack_style"] == "lattice" and not state["lattice_created"]:
        gap_left = box.left + state["gap_start"] * 32
        gap_rect = pygame.Rect(
            gap_left,
            box.top,
            state["lattice_gap_columns"] * 32,
            box.height
        )
        pygame.draw.rect(screen, (100, 255, 150), gap_rect, 2)

    # Draw bullets and any visible electron on top of the attack area.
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
    """Advance the attack cycle after the player turn and return attack damage."""
    if not state["attack_finished"]:
        raise RuntimeError("The current boss attack has not finished.")

    # Calculate damage using the electrons collected during the last turn.
    damage = calculate_attack_damage(
        base_damage,
        state["electrons_collected"]
    )
    state["electrons_collected"] = 0
    state["cation_charge"] = 2

    # Move to the next attack style, wrapping back to the first one.
    state["attack_index"] = (
        state["attack_index"] + 1
    ) % len(state["attack_styles"])
    state["attack_style"] = state["attack_styles"][state["attack_index"]]
    state["attack_timer"] = 0
    state["attack_finished"] = False
    state["bullets"].clear()
    state["spawn_timer"] = 0

    # Reset lattice progress for the next time this style is selected.
    state["lattice_waves"] = 0
    state["lattice_created"] = False
    state["gap_start"] = random_lattice_gap(state)
    state["lattice_electron_x"] = state["battle_box"].centerx

    # Clear flood-specific state so the next flood begins empty.
    state["flood_height"] = 0
    state["flood_damage_timer"] = 0
    state["flood_spawn_timer"] = 0
    state["flood_warning_timer"] = 0
    state["flood_warning_active"] = False

    # Start the next turn with a fresh, hidden electron.
    state["electron"] = create_electron(0, 0)
    state["electron_spawn_timer"] = 0
    state["electron_spawn_interval"] = random.uniform(1.5, 3.0)
    return damage


if __name__ == "__main__":
    # This preview loop runs only when bossattack.py is launched directly.
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)

    boss = initialize_boss_attack()
    player_hitbox = pygame.Rect(310, 230, 20, 20)
    player_hp = 100
    running = True

    while running:
        dt = clock.tick(60) / 1000

        # Handle quitting and the test key for starting the next attack.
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
        if player_is_invincible(boss) and int(boss["invincibility_timer"] * 10) % 2 == 0:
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
