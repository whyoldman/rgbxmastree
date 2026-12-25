# Holiday color palette for the tree branches
PALETTE = [
    (1, 0, 0),       # Red
    (0, 1, 0),       # Green
    (1, 0.7, 0),     # Gold
    (1, 0.9, 0.7),   # Warm White
    (0.2, 0.6, 1),   # Ice Blue
]

colors = [choice(PALETTE) for _ in range(num_pixels)]
levels = [random() for _ in range(num_pixels)]
directions = [choice([-1, 1]) for _ in range(num_pixels)]

try:
    while True:
        new_values = []
        for i in range(num_pixels):
            if i == STAR_INDEX:
                new_values.append(STAR_COLOR)
                continue

            # Step brightness up or down with slight random speed variation
            step = 0.04 + (random() * 0.04)
            levels[i] += step * directions[i]

            # Reverse direction at peak brightness
            if levels[i] >= 1.0:
                levels[i] = 1.0
                directions[i] = -1
            # Pick a new color once the pixel fades all the way out
            elif levels[i] <= 0.0:
                levels[i] = 0.0
                directions[i] = 1
                colors[i] = choice(PALETTE)

            r, g, b = colors[i]
            new_values.append((r * levels[i], g * levels[i], b * levels[i]))

        # Push all 25 pixel updates to the SPI bus in a single frame
        tree.value = new_values
        sleep(0.03)

except KeyboardInterrupt:
    tree.off()
    tree.close()



