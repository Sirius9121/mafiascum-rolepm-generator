# [By Sirius, 23-9-2025 V0.01]
# Roles which are allowed in Simple games:
# Bodyguard (BG), Bulletproof (BP), Doctor (DC), Gunsmith (GS), Jailkeeper (JK),
# Macho (MC), Neapolitan (NP), Neighborizer (NB), Roleblocker (RB), Role Cop (RC),
# Tracker (TR), Vanilla Cop (VC), Watcher (WA), Vanilla (V; Town VT/TV, Scum MG/NV)
# Roles which are allowed in Simple games for Town only:
# Cop (CP), Friendly Neighbor (FN), Innocent Child (IC), Mason (MS), Vigilante (VL)
# Roles which are allowed in Simple games for Mafia only:
# Juggernaut (JN)
# Modifiers which are allowed in Simple games:
# X-shot (1S/2S/3S), Odd-Night (ON), Even-Night (EN), Macho (MC), Novice (NV), Neighbor (NB)

# Standard role name mappings (using comment format as canonical)
role_mappings = {
    # Codes to full names
    "TV": "Vanilla Town",
    "VT": "Vanilla Town",
    "MG": "Mafia Goon",
    "MV": "Mafia Goon",
    "WW": "Werewolf",
    "T": "Town",
    "M": "Mafia",
    "W": "Werewolf",
    "BG": "Bodyguard",
    "BP": "Bulletproof",
    "DC": "Doctor",
    "GS": "Gunsmith",
    "JK": "Jailkeeper",
    "NP": "Neapolitan",
    "NI": "Neighborizer",
    "RB": "Roleblocker",
    "RC": "Role Cop",
    "TR": "Tracker",
    "VC": "Vanilla Cop",
    "WA": "Watcher",
    "CP": "Cop",
    "FN": "Friendly Neighbor",
    "IC": "Innocent Child",
    "MS": "Mason",
    "VL": "Vigilante",
    "JN": "Juggernaut",
    "1S": "1-shot",
    "2S": "2-shot",
    "3S": "3-shot",
    "ON": "Odd-Night",
    "EN": "Even-Night",
    "MC": "Macho",
    "NV": "Novice",
    "NB": "Neighbor"
}

# Alternative spellings to standard (for normalization)
name_normalizations = {
    # Alternative spellings to standard
    "vanilla": "Vanilla Town",
    "town vanilla": "Vanilla Town",
    "mafia goon": "Mafia Goon",
    "goon": "Mafia Goon",
    "werewolf": "Werewolf",
    "wolf": "Werewolf",
    "macho": "Macho",
    "doc": "Doctor",
    "neighbourizer": "Neighborizer",
    "masons": "Mason",
    "role blocker": "Roleblocker",
    "rolecop": "Role Cop",
    "vanillacop": "Vanilla Cop",
    "friendlyneighbor": "Friendly Neighbor",
    "innocentchild": "Innocent Child",
    "vig": "Vigilante",
    "1 shot": "1-shot",
    "2 shot": "2-shot",
    "3 shot": "3-shot",
    "odd night": "Odd-Night",
    "even night": "Even-Night",
    "neighbor": "Neighbor",
    "neighbour": "Neighbor"
}

role_abilities = {
    "TV": "You have no special abilities.",
    "VT": "You have no special abilities.",
    "MG": "You have no special abilities.",
    "MV": "You have no special abilities.",
    "WW": "You have no special abilities.",
    "BG": ", you may target a player. Assuming no interference with your action, that player will be protected from one kill that night and you will be killed in their place.",
    "BP": "You are protected from kills that target you.",
    "DC": ", you may target a player. Assuming no interference with your action, that player will be protected from one kill that night.",
    "GS": ", you may target a player. Assuming no interference with your action, you will learn whether or not that player has a gun. Mafia (except Traitors, Doctors, and Medical Students), Cops, Vigilantes, Gunsmiths, Role Cops, Vanilla Cops, PT Cops, Vengefuls, Modifier Cops, Detectives, Neapolitans, Goon Cops, Agents, Auditors, Specialists, Backups and JoATs of the aforementioned roles, Inventors that can give out the aforementioned roles, and players with inventions of the aforementioned roles have guns. (You will get \"no result\" if this action is blocked.)",
    "JK": ", you may target a player. Assuming no interference with your action, that player will be protected from kills that night, but all their actions will be blocked that night.",
    "NP": ", you may target a player. Assuming no interference with your action, you will learn whether or not that player is a Vanilla Townie.",
    "NI": ", you may target a player. Assuming no interference with your action, you will add that player to your neighborhood private topic.",
    "RB": ", you may target a player. Assuming no interference with your action, that player's active abilities will be blocked that night.",
    "RC": ", you may target a player. Assuming no interference with your action, you will learn that player's role (but not their alignment).",
    "TR": ", you may target a player. Assuming no interference with your action, you will learn who that player targeted that night. (You will get \"no result\" if this action is blocked.)",
    "VC": ", you may target a player. Assuming no interference with your action, you will learn whether or not that player is a vanilla of their faction. (A Vanilla Townie, Goon, or Serial Killer with no abilities beyond a kill is a vanilla of their faction.)",
    "WA": ", you may target a player. Assuming no interference with your action, you will learn which other players targeted that player that Night.",
    "CP": ", you may target a player. Assuming no interference with your action, you will learn whether that player wins with the Town. (You will get \"no result\" if this action is blocked.)",
    "FN": ", you may target a player. Assuming no interference with your action, that player will receive a message from the moderator that states that you are Town.",
    "IC": "The moderator will confirm your alignment.",
    "MS": "You know that {Mason_Partner} is town-aligned, and may speak to them at any time in [url={mason_pt}]your Mason PT[/url].",
    "VL": ", you may target a player. Assuming no interference with your action, that player will die.",
    "JN": ", if no other member of your faction is performing the factional kill action, you may target a player. Assuming no interference with your action, you will perform the factional kill. This action cannot be blocked or protected from.",
}

modifier_abilities = {
    "1S": "Once per game at night",
    "2S": "Twice per game at night",
    "3S": "Three times per game at night",
    "ON": "On each odd-numbered night",
    "EN": "On each even-numbered night",
    "MC": "MACHO_MODIFIER",  # Special marker for separate line handling
    "NV": "On each Night from Night 2 onwards",
    "NB": "NEIGHBOR_MODIFIER",  # Special marker for separate line handling
    "":"",
    '':""
}


# Reverse mapping for converting names to codes
name_to_code = {v.lower(): k for k, v in role_mappings.items()}

def normalize_role_name(role):
    """Normalize role name to standard format from comments"""
    role_lower = role.lower().strip()
    
    # Check if it needs normalization
    if role_lower in name_normalizations:
        return name_normalizations[role_lower].title()
    
    return role.title()

def parse_role_components(role_input):
    """Parse role input into components and return standardized parts"""
    # Convert to lowercase for matching
    role_lower = role_input.lower().strip()
    words = role_lower.split()
    
    standardized_parts = []
    i = 0
    
    while i < len(words):
        found_match = False
        
        # Try multi-word phrases first (longest matches)
        for phrase_length in range(min(3, len(words) - i), 0, -1):
            phrase = " ".join(words[i:i + phrase_length])
            
            # Check if phrase matches a standard name or normalization
            if phrase in name_to_code:
                standardized_parts.append(role_mappings[name_to_code[phrase]])
                i += phrase_length
                found_match = True
                break
            elif phrase in name_normalizations:
                standard_phrase = name_normalizations[phrase]
                standardized_parts.append(standard_phrase)
                i += phrase_length
                found_match = True
                break
        
        if not found_match:
            i += 1
    
    return standardized_parts

def role_to_code(role_parts):
    """Convert role parts to abbreviated code"""
    code_parts = []
    for part in role_parts:
        part_lower = part.lower()
        if part_lower in name_to_code:
            code_parts.append(name_to_code[part_lower])
    return "".join(code_parts)

def code_to_role(code):
    """Convert abbreviated code to full role name"""
    if not code:
        return ""
    
    # Try direct lookup first
    if code in role_mappings:
        return role_mappings[code]
    
    # Parse multi-character codes
    role_parts = []
    i = 0
    
    while i < len(code):
        found_match = False
        
        # Try longest matches first (up to 3 characters)
        for length in range(min(3, len(code) - i), 0, -1):
            substring = code[i:i + length]
            if substring in role_mappings:
                role_parts.append(role_mappings[substring])
                i += length
                found_match = True
                break
        
        if not found_match:
            i += 1
    
    return " ".join(role_parts)

def process_role_input(user_input):
    """Main function to process user input - handles both codes and full names"""
    user_input = user_input.strip()
    
    # Check if input is likely a code (short, letters/numbers only)
    if len(user_input) <= 8 and user_input.replace(" ", "").isalnum() and not any(char.islower() and char.isalpha() for char in user_input if char not in "shot"):
        # Convert to uppercase for code processing
        code_input = user_input.upper()
        # Convert code to full name
        full_name = code_to_role(code_input)
        if full_name:
            return full_name, code_input
        else:
            return user_input, code_input
    
    # More specific check for codes that might contain common lowercase patterns
    if len(user_input) <= 8 and all(c.isalnum() or c in "s-" for c in user_input):
        # Convert to uppercase for code processing
        code_input = user_input.upper()
        # Convert code to full name
        full_name = code_to_role(code_input)
        if full_name:
            return full_name, code_input
    
    # Input is likely a full role name
    # Parse and standardize the role name
    role_parts = parse_role_components(user_input)
    
    if role_parts:
        standardized_name = " ".join(role_parts)
        code = role_to_code(role_parts)
        return standardized_name, code
    else:
        # Fallback: return original input if no matches found
        return user_input, user_input

def collect_neighbor_pts():
    """Collect multiple neighbor PTs with assigned codes A, B, C, etc."""
    neighbor_pts = {}
    code_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    print("\nEnter Neighbor PT links (press Enter with blank input when done):")
    
    for i, letter in enumerate(code_letters):
        pt_link = input(f"Enter Neighbor PT {letter} link (leave blank if done): ").strip()
        if not pt_link:  # If blank input, stop collecting
            break
        neighbor_pts[letter] = pt_link
        print(f"Neighbor PT {letter} added.")
    
    return neighbor_pts

def display_all_role_pms(role_pms_list):
    """Display all role PMs at once"""
    print("\n" + "=" * 80)
    print("ALL ROLE PMs:")
    print("=" * 80)
    
    for i, rolepm in enumerate(role_pms_list, 1):
        print(f"\n--- Player {i} ---")
        print(rolepm)
        print("-" * 40)
    
    # Copy all role PMs to clipboard
    all_pms_text = "\n\n".join([f"--- Player {i+1} ---\n{pm}" for i, pm in enumerate(role_pms_list)])
    
    try:
        import pyperclip
        pyperclip.copy(all_pms_text)
        print("\nAll Role PMs copied to clipboard!")
    except ImportError:
        # Fallback: try using built-in methods for Windows
        try:
            import subprocess
            subprocess.run(['clip'], input=all_pms_text, text=True, shell=True, check=True)
            print("\nAll Role PMs copied to clipboard!")
        except Exception:
            print("\nCould not copy to clipboard - pyperclip not available")
    except Exception:
        print("\nCould not copy to clipboard")

# Define roles that ignore modifiers (except Macho)
roles_that_ignore_modifiers = {"IC", "FN"}

# Main program
game_name = input("Enter name of game: ")
game_playercount = int(input("Enter player count: "))
game_thread = input("Enter game thread link: ")
mafia_pt = input("Enter Mafia PT link: ")
werewolf_pt = input("Enter Werewolf PT link: ")
mason_pt = input("Enter Mason PT link: (leave blank if none): ")

# Collect multiple neighbor PTs
neighbor_pts = collect_neighbor_pts()

# List to store all generated role PMs
all_role_pms = []

for i in range(game_playercount):
    user_input = input(f"Enter role of player {i + 1}: ")
    
    # Handle legacy VT -> TV conversion
    if user_input == "VT":
        user_input = "TV"
    
    # Process the role input
    full_name, code = process_role_input(user_input)
    if code == "TV": 
        code = "VT"  # Maintain legacy code for Vanilla Town

    # Set color based on alignment (assuming T = Town, M = Mafia, W = Werewolf)
    if code.startswith("T") or code in ["VT", "TV"]:
        colour = "forestgreen"
        win_condition = "[b]You win when all threats to the Town have been eliminated, and at least one town-aligned player is alive.[/b]"
        factional_ability = ""
    elif code.startswith("M") or code in ["MG", "MV"]:
        colour = "red"
        win_condition = "[b]You win when the Town has been eliminated and there is at least one member of the Mafia remaining, or nothing can stop this from occurring.[/b]"
        factional_ability = '''You and your partner(s) share a factional kill each night. You must choose which of you will commit the kill. You also share a factional PT, located [url={mafia_pt}]here[/url], where you may talk at any time.

'''
    elif code.startswith("W") or code in ["WW"]:
        colour = "blue"
        win_condition = "[b]You win when all threats to the Werewolf pack have been eliminated, and at least one werewolf-aligned player is alive.[/b]"
        factional_ability = '''You and your pack share a factional kill each night. You must choose which of you will commit the kill. You also share a factional PT, located [url={werewolf_pt}]here[/url], where you may talk at any time.

'''
    else:
        colour = "gray"  # Unknown alignment
        win_condition = "[b]Unknown win condition.[/b]"
        factional_ability = ""
    
    # Extract role and modifiers from the code
    role = ""
    modifiers = ""
    
    # Define base roles (non-modifier codes)
    base_roles = {"BG", "BP", "DC", "GS", "JK", "NP", "NI", "RB", "RC", "TR", "VC", "WA", "CP", "FN", "IC", "MS", "VL", "JN", "TV", "VT", "MG", "MV", "WW"}
    
    # Define modifiers
    modifier_codes = {"1S", "2S", "3S", "ON", "EN", "MC", "NV", "NB"}
    
    # Parse the code to separate role and modifiers
    remaining_code = code
    
    # Remove alignment prefix (T, M, or W) - but handle special cases like VT, TV, MG, MV, WW
    if remaining_code.startswith(("T", "M", "W")) and remaining_code not in ["TV", "VT", "MG", "MV", "WW"]:
        remaining_code = remaining_code[1:]
    
    # Extract modifiers and role
    pos = 0
    while pos < len(remaining_code):
        found_match = False
        
        # Try to match modifiers first (check longest possible matches)
        for length in range(min(2, len(remaining_code) - pos), 0, -1):
            substring = remaining_code[pos:pos + length]
            if substring in modifier_codes:
                if modifiers:
                    modifiers += substring
                else:
                    modifiers = substring
                pos += length
                found_match = True
                break
        
        # Try to match base roles
        if not found_match:
            for length in range(min(2, len(remaining_code) - pos), 0, -1):
                substring = remaining_code[pos:pos + length]
                if substring in base_roles:
                    role = substring
                    pos += length
                    found_match = True
                    break
        
        if not found_match:
            pos += 1
    
    print(f"Player {i + 1}: {full_name} ({code})")
    print(f"Color: {colour}")
    print(f"Role: {role}")
    print(f"Modifiers: {modifiers}")
    if role == "NI" and neighbor_pt_code:
        print(f"Neighbor PT: {neighbor_pt_code}")
    print()
    
    # After parsing, ask for Mason partner if needed
    mason_partner = ""
    if role == "MS":
        mason_partner = input("Enter Mason partner's name: ")
    
    # Ask for neighbor PT selection if Neighborizer and multiple PTs exist
    selected_neighbor_pt = ""
    neighbor_pt_code = ""
    if role == "NI" and len(neighbor_pts) > 0:
        if len(neighbor_pts) == 1:
            # Only one PT, use it automatically
            neighbor_pt_code = list(neighbor_pts.keys())[0]
            selected_neighbor_pt = neighbor_pts[neighbor_pt_code]
            print(f"Neighborizer will use Neighbor PT {neighbor_pt_code}.")
        else:
            # Multiple PTs, ask which one to use
            print("\nAvailable Neighbor PTs:")
            for code, pt_link in neighbor_pts.items():
                print(f"  {code}: {pt_link}")
            while neighbor_pt_code not in neighbor_pts:
                neighbor_pt_code = input("Which Neighbor PT should this Neighborizer use? (enter code letter): ").upper().strip()
                if neighbor_pt_code not in neighbor_pts:
                    print("Invalid code. Please enter a valid neighbor PT code.")
            selected_neighbor_pt = neighbor_pts[neighbor_pt_code]
            print(f"Neighborizer will use Neighbor PT {neighbor_pt_code}.")
    
    # Get role ability text and format it if it contains variables
    role_ability_text = role_abilities.get(role, "")
    # Replace Mason PT and Mason Partner placeholders safely
    if "{mason_pt}" in role_ability_text:
        role_ability_text = role_ability_text.replace("{mason_pt}", mason_pt)
    if "{Mason_Partner}" in role_ability_text:
        role_ability_text = role_ability_text.replace("{Mason_Partner}", mason_partner)
    
    # Replace neighbor PT placeholder for Neighborizers
    if role == "NI" and selected_neighbor_pt:
        role_ability_text = role_ability_text.replace("your neighborhood private topic", f"[url={selected_neighbor_pt}]your neighborhood private topic[/url]")

    # Format factional ability text if it contains variables
    if "{mafia_pt}" in factional_ability:
        factional_ability = factional_ability.format(mafia_pt=mafia_pt)
    if "{werewolf_pt}" in factional_ability:
        factional_ability = factional_ability.format(werewolf_pt=werewolf_pt)
    
    # Ignore modifiers for specific roles, except Macho which is always allowed
    if role in roles_that_ignore_modifiers:
        # For these roles, only keep Macho modifier if present
        if "MC" in modifiers:
            modifiers_to_use = "MC"
        else:
            modifiers_to_use = ""
    else:
        modifiers_to_use = modifiers
    
    # Fix comma and capitalization for characters without timing modifiers
    # Only remove comma if there are no timing modifiers (1S, 2S, 3S, ON, EN, NV)
    timing_modifiers = {"1S", "2S", "3S", "ON", "EN", "NV"}
    has_timing_modifiers = any(mod in modifiers_to_use for mod in timing_modifiers)
    
    if not has_timing_modifiers and role_ability_text.startswith(", "):
        # Remove leading comma and capitalize the first letter
        role_ability_text = role_ability_text[2:]  # Remove ", "
        if role_ability_text:
            role_ability_text = role_ability_text[0].upper() + role_ability_text[1:]
    
    # Special handling for X-shot Bulletproof combinations
    if role == "BP" and modifiers in ["1S", "2S", "3S"]:
        shot_numbers = {"1S": "first", "2S": "first two", "3S": "first three"}
        if modifiers == "1S":
            role_ability_text = f"You are protected from the {shot_numbers[modifiers]} kill that targets you."
        else:
            role_ability_text = f"You are protected from the {shot_numbers[modifiers]} kills that target you."
        
        # Remove the X-shot modifier from modifiers_to_use since we're handling it specially
        modifiers_to_use = modifiers_to_use.replace(modifiers, "")  # Remove the shot modifier
        # Keep any other modifiers like MC (Macho)
        if "MC" in modifiers and "MC" not in modifiers_to_use:
            modifiers_to_use = "MC" + modifiers_to_use
    
    # Determine confirmation message based on role
    if code.startswith(("M", "W")) or code in ["MG", "MV", "WW"] or role == "MS":
        confirmation_text = "Confirm by replying with your role name and alignment or by posting in your PT."
    else:
        confirmation_text = "Confirm by replying with your role name and alignment."
    
    # Handle special modifiers (Macho and Neighbor)
    macho_text = ""
    neighbor_text = ""
    modifier_text = ""
    
    # Handle Neighbor modifier
    selected_neighbor_pt_for_modifier = ""
    neighbor_pt_code_for_modifier = ""
    
    if "NB" in modifiers_to_use:
        # Ask for neighbor PT selection if multiple PTs exist
        if len(neighbor_pts) > 0:
            if len(neighbor_pts) == 1:
                # Only one PT, use it automatically
                neighbor_pt_code_for_modifier = list(neighbor_pts.keys())[0]
                selected_neighbor_pt_for_modifier = neighbor_pts[neighbor_pt_code_for_modifier]
                print(f"Neighbor modifier will use Neighbor PT {neighbor_pt_code_for_modifier}.")
            else:
                # Multiple PTs, ask which one to use
                print(f"\nPlayer {i + 1} has the Neighbor modifier. Available Neighbor PTs:")
                for code, pt_link in neighbor_pts.items():
                    print(f"  {code}: {pt_link}")
                while neighbor_pt_code_for_modifier not in neighbor_pts:
                    neighbor_pt_code_for_modifier = input("Which Neighbor PT should this player use? (enter code letter): ").upper().strip()
                    if neighbor_pt_code_for_modifier not in neighbor_pts:
                        print("Invalid code. Please enter a valid neighbor PT code.")
                selected_neighbor_pt_for_modifier = neighbor_pts[neighbor_pt_code_for_modifier]
                print(f"Neighbor modifier will use Neighbor PT {neighbor_pt_code_for_modifier}.")
        else:
            # No neighbor PTs available, ask for one
            print(f"\nPlayer {i + 1} has the Neighbor modifier but no neighbor PTs were entered.")
            neighbor_pt_link = input("Enter the Neighbor PT link for this player: ").strip()
            if neighbor_pt_link:
                selected_neighbor_pt_for_modifier = neighbor_pt_link
                print(f"Neighbor PT added for this player.")
        
        # Generate the neighbor text
        if selected_neighbor_pt_for_modifier:
            neighbor_text = f"\n\nYou may speak to players in [url={selected_neighbor_pt_for_modifier}]this private topic[/url] at any time."
        else:
            neighbor_text = "\n\nYou may speak to players in your private topic at any time."
    
    # Handle both special modifiers
    remaining_modifiers = modifiers_to_use
    if "MC" in modifiers_to_use:
        macho_text = "\n\nYou cannot be protected from kills that target you."
        remaining_modifiers = remaining_modifiers.replace("MC", "")
    if "NB" in modifiers_to_use:
        remaining_modifiers = remaining_modifiers.replace("NB", "")
    
    # Process remaining modifiers normally
    if remaining_modifiers:
        modifier_text = modifier_abilities[remaining_modifiers]
    else:
        modifier_text = modifier_abilities.get("", "")
    
    rolepm = f'''[area={full_name}]Welcome to {game_name}!
    
You are a [color={colour}][b]{full_name}[/color][/b]
    
{factional_ability}{modifier_text}{role_ability_text}{neighbor_text}{macho_text}

{win_condition}

The game thread is [url={game_thread}]here[/url].

{confirmation_text}[/area]
    '''
    print(rolepm)
    
    # Add role PM to the list
    all_role_pms.append(rolepm)
    
    # Copy rolepm to clipboard
    try:
        import pyperclip
        pyperclip.copy(rolepm)
        print("Role PM copied to clipboard!")
    except ImportError:
        # Fallback: try using built-in methods for Windows
        try:
            import subprocess
            subprocess.run(['clip'], input=rolepm, text=True, shell=True, check=True)
            print("Role PM copied to clipboard!")
        except Exception:
            print("Could not copy to clipboard - pyperclip not available")
    except Exception:
        print("Could not copy to clipboard")

# After all role PMs are generated, offer option to display all at once
print(f"\nAll {game_playercount} role PMs have been generated!")
display_all_choice = input("\nWould you like to display all role PMs at once? (y/n): ").lower().strip()

if display_all_choice in ['y', 'yes']:
    display_all_role_pms(all_role_pms)