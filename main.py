# ===========================
# RANDOM USERNAME GENERATOR
# ===========================

import random
import string

# Username Components - Like games use!
PREFIXES = {
    "fantasy": ["Dark", "Shadow", "Mystic", "Ancient", "Silent", "Storm", "Frost", "Infernal", "Celestial", "Eternal"],
    "gaming": ["Pro", "Elite", "Master", "Legends", "Alpha", "Omega", "Neo", "Ultra", "Cyber", "Vortex"],
    "animals": ["Wolf", "Dragon", "Phoenix", "Tiger", "Raven", "Serpent", "Eagle", "Bear", "Fox", "Hawk"],
    "elements": ["Blaze", "Aqua", "Terra", "Zephyr", "Ember", "Frost", "Thunder", "Void", "Sonic", "Cosmic"]
}

SUFFIXES = {
    "fantasy": ["Bane", "Slayer", "Lord", "Master", "Knight", "Sage", "Warrior", "Mage", "Seeker", "Guardian"],
    "gaming": ["420", "X", "Pro", "Elite", "God", "King", "Queen", "Ace", "Star", "Force"],
    "animals": ["Paw", "Claw", "Fang", "Crest", "Wing", "Tail", "Roar", "Hunt", "Pack", "Nest"],
    "elements": ["Storm", "Wave", "Quake", "Bolt", "Surge", "Blaze", "Vortex", "Pulse", "Stream", "Nova"]
}

MIDDLE_WORDS = ["The", "Of", "And", "By", "In", "With", "For", "From", "Over", "Under"]

NUMBER_STYLES = {
    "random": lambda: str(random.randint(0, 9999)),
    "year": lambda: str(random.randint(1990, 2025)),
    "binary": lambda: bin(random.randint(0, 255))[2:].zfill(8),
    "none": lambda: ""
}


def generate_themed_username(theme="fantasy", style="prefix_suffix"):
    """
    Generate themed usernames (fantasy, gaming, animals, elements).
    
    Styles:
    - prefix_suffix: PrefixSuffix (e.g., DarkBane)
    - prefix_only: Prefix (e.g., Mystic)
    - suffix_only: Suffix (e.g., Slayer)
    - compound: PrefixMiddleSuffix (e.g., DarkTheSlayer)
    """
    if theme not in PREFIXES:
        theme = "fantasy"
    
    if style == "prefix_suffix":
        prefix = random.choice(PREFIXES[theme])
        suffix = random.choice(SUFFIXES[theme])
        return f"{prefix}{suffix}"
    
    elif style == "prefix_only":
        return random.choice(PREFIXES[theme])
    
    elif style == "suffix_only":
        return random.choice(SUFFIXES[theme])
    
    elif style == "compound":
        prefix = random.choice(PREFIXES[theme])
        middle = random.choice(MIDDLE_WORDS)
        suffix = random.choice(SUFFIXES[theme])
        return f"{prefix}{middle}{suffix}"
    
    else:
        # Default
        prefix = random.choice(PREFIXES[theme])
        suffix = random.choice(SUFFIXES[theme])
        return f"{prefix}{suffix}"


def generate_numbered_username(theme="gaming", number_style="random", prefix=True):
    """Generate username with numbers (e.g., Elite420, 1337ProGamer)."""
    if theme not in PREFIXES:
        theme = "gaming"
    
    if number_style not in NUMBER_STYLES:
        number_style = "random"
    
    number = NUMBER_STYLES[number_style]()
    
    if prefix:
        name = random.choice(PREFIXES[theme])
        return f"{name}{number}"
    else:
        name = random.choice(SUFFIXES[theme])
        return f"{number}{name}"


def generate_cool_username(length=None):
    """
    Generate cool usernames with mixed case and numbers.
    If length not specified, creates natural-looking names.
    """
    if length and length > 0:
        # Fallback to character-based generation
        characters = string.ascii_letters + string.digits
        username = ''.join(random.choice(characters) for _ in range(length))
        # Randomize case for coolness
        username = ''.join(random.choice([c.upper(), c.lower()]) if c.isalpha() else c for c in username)
        return username
    
    # Natural themed names
    themes = list(PREFIXES.keys())
    theme = random.choice(themes)
    styles = ["prefix_suffix", "numbered"]
    
    if random.choice(styles) == "prefix_suffix":
        return generate_themed_username(theme, "prefix_suffix")
    else:
        return generate_numbered_username(theme, "random")


def generate_rare_username(length=8, char_set="alphanumeric"):
    """
    Generate rare usernames with special characters.
    
    char_set options:
    - alphanumeric: a-z, A-Z, 0-9
    - with_symbols: alphanumeric + !@#$%^&*
    - minimal: a-z, 0-9 only
    """
    if char_set == "alphanumeric":
        characters = string.ascii_letters + string.digits
    elif char_set == "with_symbols":
        characters = string.ascii_letters + string.digits + "!@#$%^&*_-"
    elif char_set == "minimal":
        characters = string.ascii_lowercase + string.digits
    else:
        characters = string.ascii_letters + string.digits
    
    username = ''.join(random.choice(characters) for _ in range(length))
    return username


def generate_batch_usernames(count=10, generator_type="themed", **kwargs):
    """
    Generate multiple random usernames at once.
    
    generator_type: "themed", "numbered", "cool", "rare"
    """
    usernames = set()
    
    generators = {
        "themed": lambda: generate_themed_username(kwargs.get("theme", "fantasy")),
        "numbered": lambda: generate_numbered_username(kwargs.get("theme", "gaming")),
        "cool": lambda: generate_cool_username(),
        "rare": lambda: generate_rare_username(kwargs.get("length", 8))
    }
    
    generator = generators.get(generator_type, generators["themed"])
    
    # Keep generating until we have random usernames
    while len(usernames) < count:
        usernames.add(generator())
    
    return sorted(list(usernames))


def display_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("    ✨ RANDOM USERNAME GENERATOR ✨")
    print("="*60)
    print("\n[1] Generate Themed Usernames (Fantasy, Gaming, Animals, Elements)")
    print("[2] Generate Numbered Usernames (e.g., Elite420, 1337ProGamer)")
    print("[3] Generate Cool Usernames (Mixed Case & Numbers)")
    print("[4] Generate Rare Usernames (Alphanumeric/Symbols)")
    print("[5] Generate Batch (Multiple at once)")
    print("[6] Exit")


def display_themed_menu():
    """Display themes menu."""
    print("\n🎨 SELECT THEME:")
    print("[1] Fantasy (Dark, Mystic, Slayer, etc.)")
    print("[2] Gaming (Pro, Elite, Master, etc.)")
    print("[3] Animals (Wolf, Dragon, Phoenix, etc.)")
    print("[4] Elements (Blaze, Aqua, Thunder, etc.)")
    print("[5] Random Theme")
    return input("Choose (1-5): ").strip()


def display_style_menu():
    """Display username style options."""
    print("\n🎭 SELECT STYLE:")
    print("[1] Prefix + Suffix (e.g., DarkBane)")
    print("[2] Prefix Only (e.g., Mystic)")
    print("[3] Suffix Only (e.g., Slayer)")
    print("[4] Compound (e.g., DarkTheSlayer)")
    return input("Choose (1-4): ").strip()


def main():
    """Main program loop."""
    while True:
        display_menu()
        choice = input("\nSelect option (1-6): ").strip()
        
        if choice == '1':
            theme_choice = display_themed_menu()
            themes = ["fantasy", "gaming", "animals", "elements"]
            if theme_choice == '5':
                theme = random.choice(themes)
            elif theme_choice in ['1', '2', '3', '4']:
                theme = themes[int(theme_choice) - 1]
            else:
                print("❌ Invalid choice.")
                continue
            
            style_choice = display_style_menu()
            styles = ["prefix_suffix", "prefix_only", "suffix_only", "compound"]
            if style_choice in ['1', '2', '3', '4']:
                style = styles[int(style_choice) - 1]
            else:
                print("❌ Invalid choice.")
                continue
            
            print("\n" + "="*60)
            print(f"🎮 THEMED USERNAMES - {theme.upper()} / {style.upper()}")
            print("="*60)
            for i in range(1, 6):
                username = generate_themed_username(theme, style)
                print(f"{i}. {username}")
            print()
        
        elif choice == '2':
            theme_choice = display_themed_menu()
            themes = ["fantasy", "gaming", "animals", "elements"]
            if theme_choice == '5':
                theme = random.choice(themes)
            elif theme_choice in ['1', '2', '3', '4']:
                theme = themes[int(theme_choice) - 1]
            else:
                print("❌ Invalid choice.")
                continue
            
            print("\n📊 SELECT NUMBER STYLE:")
            print("[1] Random (0-9999)")
            print("[2] Year (1990-2025)")
            print("[3] Binary (8-bit)")
            number_choice = input("Choose (1-3): ").strip()
            num_styles = ["random", "year", "binary"]
            if number_choice in ['1', '2', '3']:
                num_style = num_styles[int(number_choice) - 1]
            else:
                num_style = "random"
            
            print("\n" + "="*60)
            print(f"🎮 NUMBERED USERNAMES - {theme.upper()}")
            print("="*60)
            for i in range(1, 6):
                username = generate_numbered_username(theme, num_style)
                print(f"{i}. {username}")
            print()
        
        elif choice == '3':
            print("\n" + "="*60)
            print("🎮 COOL USERNAMES")
            print("="*60)
            for i in range(1, 6):
                username = generate_cool_username()
                print(f"{i}. {username}")
            print()
        
        elif choice == '4':
            length = input("Enter username length (default 8): ").strip()
            try:
                length = int(length) if length else 8
                if length < 3 or length > 20:
                    print("❌ Length must be between 3 and 20.")
                    continue
            except ValueError:
                print("❌ Please enter a valid number.")
                continue
            
            print("\n🔤 SELECT CHARACTER SET:")
            print("[1] Alphanumeric (a-z, A-Z, 0-9)")
            print("[2] With Symbols (!@#$%^&*)")
            print("[3] Minimal (a-z, 0-9)")
            char_choice = input("Choose (1-3): ").strip()
            char_sets = ["alphanumeric", "with_symbols", "minimal"]
            char_set = char_sets[int(char_choice) - 1] if char_choice in ['1', '2', '3'] else "alphanumeric"
            
            print("\n" + "="*60)
            print(f"🎮 RARE USERNAMES - LENGTH {length}")
            print("="*60)
            for i in range(1, 6):
                username = generate_rare_username(length, char_set)
                print(f"{i}. {username}")
            print()
        
        elif choice == '5':
            count = input("How many usernames? (default 10, max 50): ").strip()
            try:
                count = int(count) if count else 10
                if count < 1 or count > 50:
                    print("❌ Please enter between 1 and 50.")
                    continue
            except ValueError:
                print("❌ Please enter a valid number.")
                continue
            
            gen_choice = input("Generator type (themed/numbered/cool/rare): ").strip().lower()
            if gen_choice not in ["themed", "numbered", "cool", "rare"]:
                gen_choice = "themed"
            
            print("\n" + "="*60)
            print(f"🎮 BATCH GENERATION - {gen_choice.upper()} ({count} usernames)")
            print("="*60 + "\n")
            
            usernames = generate_batch_usernames(count, gen_choice)
            for i, username in enumerate(usernames, 1):
                print(f"{i:2d}. {username}")
            print()
        
        elif choice == '6':
            print("\n👋 Thanks for using Username Generator!")
            print("="*60 + "\n")
            break
        
        else:
            print("❌ Invalid option. Please select 1-6.")


if __name__ == "__main__":
    main()

