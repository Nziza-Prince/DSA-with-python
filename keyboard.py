# Define QWERTY keyboard layout
qwerty_rows = [
    "`1234567890-=~!@#$%^&*()_+",
    "qwertyuiop[]\\{}|",
    "asdfghjkl;'\":",
    "zxcvbnm,./<>?"
]

# Build adjacency map for all keys
def build_adjacent_map(rows):
    adjacent = {}
    for row in rows:
        for i, char in enumerate(row):
            neighbors = set()
            if i > 0:  # Left neighbor
                neighbors.add(row[i - 1])
            if i < len(row) - 1:  # Right neighbor
                neighbors.add(row[i + 1])
            adjacent[char] = neighbors
    return adjacent

adjacent_map = build_adjacent_map(qwerty_rows)

# Reverse Shift key effects
shift_map = {
    "~": "`", "!": "1", "@": "2", "#": "3", "$": "4", "%": "5",
    "^": "6", "&": "7", "*": "8", "(": "9", ")": "0", "_": "-",
    "+": "=", "{": "[", "}": "]", "|": "\\", ":": ";", "\"": "'",
    "<": ",", ">": ".", "?": "/"
}

# Decrypt function
def decrypt_keyboard_cipher(cipher_text):
    results = []
    for char in cipher_text:
        possible_chars = set()

        # Add adjacent keys if available
        if char in adjacent_map:
            possible_chars.update(adjacent_map[char])

        # Reverse Shift key if applicable
        if char in shift_map:
            possible_chars.add(shift_map[char])

        # Add original character
        possible_chars.add(char)
        results.append(possible_chars)

    # Generate all combinations of possible characters
    from itertools import product
    all_combinations = product(*results)

    # Convert combinations to strings
    return ["".join(option) for option in all_combinations]

# Input cipher text
cipher_text = "BUH'tdy,|Bim5y~Bdt76yQ"

# Decrypt the cipher
decoded_options = decrypt_keyboard_cipher(cipher_text)

# Display limited results for readability
print("Possible Decoded Outputs (showing up to 20):")
for option in decoded_options[:20]:
    print(option)
