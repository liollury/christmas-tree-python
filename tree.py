import sys
import time
import random

# Codes ANSI pour les couleurs
colors = {
    'green': '\033[32m',
    'red': '\033[31m',
    'yellow': '\033[33m',
    'blue': '\033[34m',
    'magenta': '\033[35m',
    'cyan': '\033[36m',
    'brown': '\033[38;5;94m',
    'reset': '\033[0m'
}

def move_cursor_top_left():
    """Place le curseur en haut à gauche sans effacer l'écran"""
    sys.stdout.write('\033[H')

def generate_tree(levels=10):
    tree_lines = []
    for i in range(levels):
        spaces = ' ' * (levels - i)
        leaves = '*' * (2 * i + 1)
        tree_lines.append(spaces + leaves + spaces)
    return tree_lines

def decorate_tree(tree_lines, star_on=True):
    decorated = []
    for idx, line in enumerate(tree_lines):
        new_line = ''
        for char in line:
            if char == '*':
                if idx == 0 and star_on:
                    new_line += colors['yellow'] + '*' + colors['green']
                else:
                    if random.random() < 0.2:
                        color = random.choice(['red','yellow','blue','magenta','cyan'])
                        new_line += colors[color] + 'o' + colors['green']
                    else:
                        new_line += colors['green'] + '*'
            else:
                new_line += char
        decorated.append(new_line + colors['reset'])
    return decorated

def add_trunk(levels=10):
    spaces = ' ' * (levels - 1)
    trunk_line = spaces + colors['brown'] + '||' + colors['reset']
    return [trunk_line for _ in range(2)]

def animate_text(text, width):
    animated_text = ''
    for char in text:
        color = random.choice(['red','yellow','blue','magenta','cyan'])
        animated_text += colors[color] + char
    animated_text += colors['reset']
    padding = ' ' * ((width - len(text)) // 2 + 1)
    return padding + animated_text

def animate_tree(levels=12, frames=50, delay=0.2, text="Your text here"):
    tree = generate_tree(levels)
    trunk = add_trunk(levels)
    for frame in range(frames):
        move_cursor_top_left()
        star_on = (frame % 2 == 0)
        decorated = decorate_tree(tree, star_on=star_on)
        for line in decorated:
            print(line)
        for line in trunk:
            print(line)
        print(animate_text(text, levels * 2))
        sys.stdout.flush()
        time.sleep(delay)

if __name__ == "__main__":
    # Affiche des lignes vides au démarrage pour "réserver" l'espace
    print("\n" * 20)
    animate_tree(levels=12, frames=200, delay=0.2, text="Bonnes fêtes !!")
