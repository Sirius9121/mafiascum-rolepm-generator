# [By Sirius, 4-11-2025 V0.1]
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


#Active Roles which are allowed in Regular games:
#Alien, Bodyguard, Commuter, Cop, Detective, Doctor, Fruit Vendor, Goon Cop, Gunsmith, Hider, Jack-of-all-trades, Jailkeeper, Macho, Medical Student, Messenger, Motion Detector, Neapolitan, Neighborizer, PT Cop, Reporter, Roleblocker, Role Cop, Rolestopper, Role Watcher, Shield, Tracker, Traffic Analyst, Vanilla, Vanilla Cop, Watcher
#Passive Roles which are allowed in Regular games:
#Ascetic, Bulletproof, Companion, Macho, Neighbor, Universal Backup
#Roles which are allowed in Regular games for Town only:
#Friendly Neighbor, Innocent Child, Mason, Vigilante, any roles listed as "for any alignment"
#Roles which are allowed in Regular games for Mafia only:
#Juggernaut, Ninja
#Modifiers which are allowed in Regular games:
#Activated, Any Night Specific (Odd-Night, Night X, Novice), Disloyal, Indecisive, Lazy, Loyal, Non-Consecutive Night, Personal, Weak, X-shot

# Standard role name mappings (using comment format as canonical)
import re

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
    ,
    # Additional Regular / Passive / Special roles
    "AL": "Alien",
    "CM": "Commuter",
    "DT": "Detective",
    "FV": "Fruit Vendor",
    "GC": "Goon Cop",
    "HD": "Hider",
    "JA": "Jack-of-all-trades",
    "MD": "Medical Student",
    "ME": "Messenger",
    "MT": "Motion Detector",
    "PC": "PT Cop",
    "RP": "Reporter",
    "RS": "Rolestopper",
    "RW": "Role Watcher",
    "SH": "Shield",
    "TA": "Traffic Analyst",
    "AS": "Ascetic",
    "CO": "Companion",
    "UB": "Universal Backup",
    "NJ": "Ninja",
    "AC": "Activated",
    "DL": "Disloyal",
    "ID": "Indecisive",
    "LZ": "Lazy",
    "LY": "Loyal",
    "NC": "Non-Consecutive Night",
    "PR": "Personal",
    "WK": "Weak",
    "NX": "Night-X"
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
    "neighbor": "Neighbor",
    "neighbour": "Neighbor",
    "JOAT": "Jack-Of-All-Trades",
    "even night": "Even-Night",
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
    # Placeholder abilities for additional/regular roles
    "AL": ", you may target a player. Assuming no interference with your action, all actions used by that player that Night, and all other actions targeted at that player that Night, will be blocked.",
    "CM": ", you may leave town that night, becoming completely untargetable and unable to act during that night.",
    "DT": ", you may target a player. Assuming no interference with your action, you will learn whether or not that player has attempted to use an active killing ability on another player this game. (You will get \"no result\" if this action is blocked.)",
    "FV": ", you may target a player. Assuming no interference with your action, that player will be told they received fruit (but not who sent it).",
    "GC": ", you may investigate another player to discover if they are a Mafia Goon or not. If your action fails, you will receive 'No Result.'",
    "HD": ", you may target another player to hide behind them. If you are targeted by a killing action, it will fail. However, if your target is killed, you will also die.",
    "JA": "You have the following active abilities, but may use only one per Night. The specific abilities assigned to you will be listed below as once-in-the-game night uses (1-shot).",
    "MD": ", you may target a player. Assuming no interference with your action, if that player is Vanilla, that player will be protected from one kill that night.",
    "ME": ", you may send a message to another player by PMing the moderator, who will pass on the message as coming from a Messenger. This will not inform them of who sent the message.",
    "MT": ", you may target another player to detect motion around them. You will detect motion if your target performed any actions that night, or any actions were performed on them. If your action fails, you will receive 'No Result.'",
    "PC": ", you may investigate another player to learn whether or not they have access to a Private Topic in this game. If your action fails, you will receive 'No Result.'",
    "RP": ", you may target another player to learn if they performed any actions that night. If your action fails, you will receive 'No Result.'",
    "RS": ", you may target another player to prevent any actions targeting them from succeeding.",
    "RW": ", you may watch another player to find the roles that visited them, if any. If your action fails, you will receive 'No Result.'",
    "SH": ", you may target another player. If that player would otherwise kill another player on that night, you will die instead.",
    "TA": ", you may investigate another player to learn whether or not they are able to communicate privately in this game, through access to a Private Topic with other living players or through an ability. If your action fails, you will receive 'No Result.'",
    "AS": "Any non-killing actions that target you will fail.",
    "CO": ", you know that {Companion_Target} is town-aligned.",
    "UB": "You will inherit the role of Town power roles who die, losing this ability in the process.",
    "NJ": "If you are performing the Mafia night kill, you may use your Ninja ability to have the kill be unable to be detected by action investigative roles (such as Tracker and Watcher).",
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
    "AC": "You can choose whether or not you want to activate this ability at night. When you activate your ability",
    "DL": "This ability can only be used successfully on someone who has a different alignment, and will fail if you target someone with the same alignment.",
    "ID": "You cannot target the same player with this ability two nights in a row.",
    "LZ": "This ability will fail if there is only one non-town player left alive.",
    "LY": "This ability can only be used successfully on someone who shares your alignment, and will fail if you target someone with a different alignment.",
    "NC": "You cannot use this ability two nights in a row.",
    "PR": "This does not affect factional actions (such as the Mafia's factional kill).",
    "WK": "If you target a non-town player with this ability, you will die.",
    "NX": "On night {nights},",
    "BP": "You are protected from kills that target you.",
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
    # Quick direct-name lookup: if the exact lowercase input matches a known full name,
    # treat it as a name (this fixes inputs like 'cop' -> CP, 'doctor' -> DC).
    low = user_input.lower()
    if low in name_to_code:
        code = name_to_code[low]
        return role_mappings[code], code
    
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

# If user selected the special Test Set name, prefill links and neighbor PTs
test_set_mode = False
if game_name.strip().lower() in ["test set", "testset", "test", "tset"]:
    test_set_mode = True
    print("Test Set detected — auto-loading test threads and neighbor PTs and skipping related prompts.")

# Always ask for player count (keep flexible for test runs)
game_playercount = int(input("Enter player count: "))

if test_set_mode:
    # Prefill all the common thread links and neighbor PTs as requested
    game_thread = "https://www.thread.com"
    mafia_pt = "https://www.mafia.com"
    werewolf_pt = "https://www.wolf.com"
    mason_pt = "https://www.mason.com"
    neighbor_pts = {
        "A": "https://www.neigha.com",
        "B": "https://www.neighb.com",
    }
    # Note: neighbor_pts are prefilled for Test Set; user will be prompted to choose which PT to use per player
else:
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
    
    # Pre-process the role input to detect explicit Night-X specifications like "Night 2" or "Night 2,4"
    detected_nx_nights = None
    detected_nc = False
    tmp_input = user_input
    # First detect and remove 'Non-Consecutive Night' phrases (to avoid mis-parsing them as NX)
    nc_match = re.search(r"(?i)\bnon[- ]?consecutive(?:\s+night(?:\s*[0-9]+(?:\s*(?:,|and|-)\s*[0-9]+)*)?)?\b", tmp_input)
    if nc_match:
        detected_nc = True
        # remove the whole matched phrase so it doesn't create an NX match
        tmp_input = tmp_input[:nc_match.start()] + tmp_input[nc_match.end():]

    # Look for patterns like 'night 2', 'night 2,4', 'night 2 and 4'
    nx_match = re.search(r"(?i)\bnight\s*([0-9]+(?:\s*(?:,|and|-)\s*[0-9]+)*)\b", tmp_input)
    if nx_match:
        nums_str = nx_match.group(1)
        # extract all numbers
        nums = re.findall(r"\d+", nums_str)
        if nums:
            detected_nx_nights = nums
        # remove the matched night phrase from the temporary input before processing
        tmp_input = tmp_input[:nx_match.start()] + tmp_input[nx_match.end():]

    # Process the role input (using cleaned input if needed)
    full_name, code = process_role_input(tmp_input)
    # If nights were detected inline, ensure NX modifier is present in the code so later logic handles it
    if detected_nx_nights:
        if isinstance(code, str) and "NX" not in code:
            code = (code or "") + "NX"
        # Insert a human-readable Night X phrase into the full role name so the PM header shows it
        # Build a nicely formatted nights string: 'Night 4' or 'Nights 2 and 4' or 'Nights 2, 3 and 4'
        nums = detected_nx_nights
        if nums:
            if len(nums) == 1:
                nights_text = f"Night {nums[0]}"
            elif len(nums) == 2:
                nights_text = f"Nights {nums[0]} and {nums[1]}"
            else:
                nights_text = "Nights " + ", ".join(nums[:-1]) + " and " + nums[-1]
            # Insert the nights_text after the first word of the full_name (so 'Town' stays first)
            parts = full_name.split(" ", 1)
            if len(parts) > 1:
                full_name = f"{parts[0]} {nights_text} {parts[1]}"
            else:
                full_name = f"{nights_text} {full_name}"
    # If a 'Non-Consecutive' phrase was detected earlier, add it into the display name
    if detected_nc:
        parts = full_name.split(" ", 1)
        nc_text = "Non-Consecutive Night"
        if len(parts) > 1:
            full_name = f"{parts[0]} {nc_text} {parts[1]}"
        else:
            full_name = f"{nc_text} {full_name}"
        # ensure NC code present
        if isinstance(code, str) and "NC" not in code:
            code = (code or "") + "NC"
    if code == "TV": 
        code = "VT"  # Maintain legacy code for Vanilla Town

    # Alignment will be determined after parsing the base role and modifiers so we can
    # distinguish composite codes (like MSBP) from explicit alignment prefixes.
    colour = None
    win_condition = None
    factional_ability = None
    
    # Extract role and modifiers from the code
    base_roles_found = []
    modifiers = ""

    # Initialize per-player neighbor variables. The presence of entries in neighbor_pts
    # will cause the script to prompt the user to choose per-player (just like manual entry).
    neighbor_pt_code = ""
    selected_neighbor_pt = ""
    
    # Define base roles (non-modifier codes)
    base_roles = {"BG", "BP", "DC", "GS", "JK", "NP", "NI", "RB", "RC", "TR", "VC", "WA", "CP", "FN", "IC", "MS", "VL", "JN", "TV", "VT", "MG", "MV", "WW",
                  # newly added regular/passive/special roles
                  "AL", "CM", "DT", "FV", "GC", "HD", "JA", "MD", "ME", "MT", "PC", "RP", "RS", "RW", "SH", "TA", "AS", "CO", "UB", "NJ"}

    # Define modifiers
    modifier_codes = {"1S", "2S", "3S", "ON", "EN", "MC", "NV", "NB",
                      # newly added modifiers
                      "AC", "DL", "ID", "LZ", "LY", "NC", "PR", "WK", "NX", "BP"}
    
    # Parse the code to separate role and modifiers
    remaining_code = code
    
    # Remove alignment prefix (T, M, or W) - but handle special cases like VT, TV, MG, MV, WW
    if remaining_code.startswith(("T", "M", "W")) and remaining_code not in ["TV", "VT", "MG", "MV", "WW"]:
        remaining_code = remaining_code[1:]
    
    # Decide whether BP (Bulletproof) should be treated as a modifier or as a standalone role.
    # If another base role (besides BP) is present in the remaining_code, allow BP-as-modifier.
    # Otherwise, prefer resolving BP as the base role.
    bp_as_modifier_allowed = any(br != "BP" and br in remaining_code for br in base_roles)
    
    # Extract modifiers and role
    pos = 0
    while pos < len(remaining_code):
        found_match = False
        
        # Try to match modifiers first (check longest possible matches)
        for length in range(min(2, len(remaining_code) - pos), 0, -1):
            substring = remaining_code[pos:pos + length]
            if substring in modifier_codes:
                # Special-case: only treat BP as a modifier when another base role exists in the code.
                if substring == "BP" and not bp_as_modifier_allowed:
                    # skip treating BP as a modifier here; let it be matched as a base role below
                    continue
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
                    base_roles_found.append(substring)
                    pos += length
                    found_match = True
                    break
        
        if not found_match:
            pos += 1
    
    # Determine primary role from any base roles found (allow Mason to be additional)
    role = ""
    if base_roles_found:
        # prefer a non-Mason base role as primary if present
        primary = None
        for br in base_roles_found:
            if br != "MS":
                primary = br
                break
        if not primary:
            primary = base_roles_found[0]
        role = primary

    # Determine alignment/color now that 'role' has been parsed from the code
    alignment_explicit = False
    if code and code[0] in ("T", "M", "W"):
        # If the first two characters form a known base role (e.g. 'MS'), then the leading
        # letter is part of that role and not an alignment prefix. Otherwise treat the
        # single leading letter as an explicit alignment prefix (this covers cases like
        # 'M1SBP' where modifiers come after the alignment letter).
        two = code[:2] if len(code) >= 2 else code
        if two not in base_roles:
            alignment_explicit = True

    if (alignment_explicit and code[0] == "T") or code in ["VT", "TV"]:
        colour = "forestgreen"
        win_condition = "[b]You win when all threats to the Town have been eliminated, and at least one town-aligned player is alive.[/b]"
        factional_ability = ""
    elif (alignment_explicit and code[0] == "M") or code in ["MG", "MV"]:
        colour = "red"
        win_condition = "[b]You win when the Town has been eliminated and there is at least one member of the Mafia remaining, or nothing can stop this from occurring.[/b]"
        factional_ability = '''You and your partner(s) share a factional kill each night. You must choose which of you will commit the kill. You also share a factional PT, located [url={mafia_pt}]here[/url], where you may talk at any time.

'''
    elif (alignment_explicit and code[0] == "W") or code in ["WW"]:
        colour = "blue"
        win_condition = "[b]You win when all threats to the Werewolf pack have been eliminated, and at least one werewolf-aligned player is alive.[/b]"
        factional_ability = '''You and your pack share a factional kill each night. You must choose which of you will commit the kill. You also share a factional PT, located [url={werewolf_pt}]here[/url], where you may talk at any time.

'''
    else:
        # Fallback: infer alignment from the base role when possible; default to Town.
        if role in {"MG", "MV", "JN", "NJ"}:
            colour = "red"
            win_condition = "[b]You win when the Town has been eliminated and there is at least one member of the Mafia remaining, or nothing can stop this from occurring.[/b]"
            factional_ability = '''You and your partner(s) share a factional kill each night. You must choose which of you will commit the kill. You also share a factional PT, located [url={mafia_pt}]here[/url], where you may talk at any time.

'''
        elif role in {"WW"}:
            colour = "blue"
            win_condition = "[b]You win when all threats to the Werewolf pack have been eliminated, and at least one werewolf-aligned player is alive.[/b]"
            factional_ability = '''You and your pack share a factional kill each night. You must choose which of you will commit the kill. You also share a factional PT, located [url={werewolf_pt}]here[/url], where you may talk at any time.

'''
        else:
            colour = "forestgreen"
            win_condition = "[b]You win when all threats to the Town have been eliminated, and at least one town-aligned player is alive.[/b]"
            factional_ability = ""

    print(f"Player {i + 1}: {full_name} ({code})")
    print(f"Color: {colour}")
    print(f"Role: {role}")
    print(f"Modifiers: {modifiers}")
    if role == "NI" and neighbor_pt_code:
        print(f"Neighbor PT: {neighbor_pt_code}")
    print()
    
    # After parsing, ask for Mason partner if needed (if Mason is present in any form)
    mason_partner = ""
    if "MS" in base_roles_found:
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
    # Ask for Companion assigned player name if role == CO
    companion_target = ""
    if role == "CO":
        companion_target = input("Enter the player name assigned as your Companion (leave blank if none): ").strip()

    role_ability_text = role_abilities.get(role, "")

    # Special interactive handling for Jack-of-all-trades (JA): collect a list
    # of active abilities the player may use once each (1-shot) and present
    # them in the PM. The player may only use one ability per Night.
    if role == "JA":
        print("\nConfiguring Jack-of-all-trades abilities for this player.")
        ja_abilities = []
        while True:
            abil_input = input("Enter an active role name or code to add to the JOAT (leave blank to finish): ").strip()
            if not abil_input:
                break
            # Normalize and obtain code for the entered role name or code
            abil_full, abil_code = process_role_input(abil_input)
            # Ensure code is uppercase when present
            if isinstance(abil_code, str):
                abil_code = abil_code.upper()

            # If process_role_input didn't return a full name but code maps, try mapping
            if (not abil_full or abil_full == abil_input) and abil_code in role_mappings:
                abil_full = role_mappings[abil_code]

            # Fallback to title-cased input if nothing resolved
            if not abil_full:
                abil_full = abil_input.title()

            # Get the role's ability text if available
            abil_desc = ""
            if abil_code and abil_code in role_abilities:
                abil_desc = role_abilities[abil_code]
                # Remove leading comma and space if present
                if abil_desc.startswith(", "):
                    abil_desc = abil_desc[2:]
                # Lowercase first character so it reads naturally after the prefix
                if abil_desc:
                    abil_desc = abil_desc[0].lower() + abil_desc[1:]

            ja_abilities.append((abil_full, abil_code, abil_desc))

        if ja_abilities:
            lines = ["You have the following active abilities, but may use only one per Night:\n"]
            for full, code2, desc in ja_abilities:
                if desc:
                    lines.append(f"Once in the game at night, {desc}")
                else:
                    lines.append(f"Once in the game at night, you may use the {full} ability.")
            role_ability_text = "\n".join(lines)
        else:
            # If none provided, fall back to placeholder
            role_ability_text = "You have no special active abilities configured."
    # Replace Mason PT and Mason Partner placeholders safely
    if "{mason_pt}" in role_ability_text:
        role_ability_text = role_ability_text.replace("{mason_pt}", mason_pt)
    if "{Mason_Partner}" in role_ability_text:
        role_ability_text = role_ability_text.replace("{Mason_Partner}", mason_partner)
    # Replace Companion placeholder if present
    if "{Companion_Target}" in role_ability_text:
        role_ability_text = role_ability_text.replace("{Companion_Target}", companion_target)

    # If Mason appears alongside another base role, append Mason's passive ability
    if "MS" in base_roles_found and role != "MS":
        mason_text = role_abilities.get("MS", "")
        if "{Mason_Partner}" in mason_text:
            mason_text = mason_text.replace("{Mason_Partner}", mason_partner)
        if "{mason_pt}" in mason_text:
            mason_text = mason_text.replace("{mason_pt}", mason_pt)
        # Append with spacing for readability
        if role_ability_text:
            role_ability_text = role_ability_text.rstrip() + "\n\n" + mason_text
        else:
            role_ability_text = mason_text
    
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
    # Only remove comma if there are no timing modifiers (1S, 2S, 3S, ON, EN, NV, NX)
    timing_modifiers = {"1S", "2S", "3S", "ON", "EN", "NV", "NX"}
    has_timing_modifiers = any(mod in modifiers_to_use for mod in timing_modifiers)
    
    if not has_timing_modifiers and role_ability_text.startswith(", "):
        # Remove leading comma and capitalize the first letter
        role_ability_text = role_ability_text[2:]  # Remove ", "
        if role_ability_text:
            role_ability_text = role_ability_text[0].upper() + role_ability_text[1:]

    # Special-case Commuter wording: use 'at night' when there are no timing modifiers,
    # but use 'that night' when a timing modifier is present (so '1-shot Commuter' reads
    # as leaving 'that night' for a specific timed use).
    if role == "CM":
        if has_timing_modifiers:
            # ensure the existing phrasing uses 'that night'
            role_ability_text = role_ability_text.replace(" at night", " that night")
        else:
            # Replace only the first occurrence so 'during that night' remains correct
            role_ability_text = role_ability_text.replace(" that night", " at night", 1)
    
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

    # Split remaining modifiers into pre (timing/usage) and post (behavioral) texts
    pre_modifier_text = ""
    post_modifier_text = ""

    # Collect individual modifier codes from the concatenated remaining_modifiers string
    mods_found = []
    s = remaining_modifiers or ""
    pos2 = 0
    while pos2 < len(s):
        matched = False
        # try longest matches first (2 chars)
        for length in range(min(2, len(s) - pos2), 0, -1):
            sub = s[pos2:pos2 + length]
            if sub and sub in modifier_abilities:
                mods_found.append(sub)
                pos2 += length
                matched = True
                break
        if not matched:
            pos2 += 1
    # Classify modifiers: timing/number-of-uses go before the ability text
    timing_mods = {"1S", "2S", "3S", "ON", "EN", "NV"}
    # Detect timing modifiers immediately preceding BP so they attach to Bulletproof specifically
    bp_specific_timing = None
    processed_mods = []
    i_mod = 0
    while i_mod < len(mods_found):
        m = mods_found[i_mod]
        # If a timing modifier is immediately followed by BP, attach it to BP
        if m in timing_mods and i_mod + 1 < len(mods_found) and mods_found[i_mod + 1] == "BP":
            bp_specific_timing = m
            # skip adding this timing to the processed_mods (it will be consumed by BP)
            i_mod += 1
            continue
        processed_mods.append(m)
        i_mod += 1

    # Use the processed list for further classification
    mods_found = processed_mods

    # Prepare special handling for Bulletproof-as-modifier
    bp_desc_raw = None
    for m in mods_found:
        # Special handling for Night-X (NX): ask which nights
        if m == "NX":
            # Use detected inline nights if present, otherwise prompt the user
            if detected_nx_nights:
                nums = detected_nx_nights
            else:
                nights_input = input("Enter night numbers for Night-X modifier (comma-separated, e.g. 2,4): ").strip()
                nums = re.findall(r"\d+", nights_input)

            if nums:
                if len(nums) == 1:
                    nights_str = nums[0]
                elif len(nums) == 2:
                    nights_str = f"{nums[0]} and {nums[1]}"
                else:
                    nights_str = ", ".join(nums[:-1]) + " and " + nums[-1]
                template = modifier_abilities.get("NX", "On Night {nights},")
                text = template.replace("{nights}", nights_str)
            else:
                text = ""
        else:
            text = modifier_abilities.get(m, "")

        if not text:
            continue

        # Capture Bulletproof modifier description for special placement
        if m == "BP":
            # Get Bulletproof's canonical ability text from role_abilities
            bp_desc_raw = role_abilities.get("BP", "")
            # Skip adding BP to post_modifier_text here; we'll insert it between pre and main ability text
            continue

        if m in timing_mods or m == "NX":
            # put timing/usage info before the ability text
            # keep them inline, separated by a space
            if pre_modifier_text:
                pre_modifier_text += " " + text
            else:
                pre_modifier_text = text
        else:
            # behavioral modifiers (disloyal, loyal, indecisive, weak, etc.) go after the ability text
            # separate each with two newlines for readability
            post_modifier_text += "\n\n" + text
    
    # If Bulletproof was specified as a modifier, create its combined text
    bp_combined = ""
    if bp_desc_raw:
        bp_desc = bp_desc_raw.lstrip(', ').strip()
        # If a timing modifier specifically applied to BP (e.g., 1S immediately before BP),
        # prefer X-shot phrasing rather than the generic BP sentence.
        shot_map = {"1S": "first", "2S": "first two", "3S": "first three"}
        if bp_specific_timing in shot_map:
            if bp_specific_timing == "1S":
                bp_combined = f"You are protected from the {shot_map[bp_specific_timing]} kill that targets you"
            else:
                bp_combined = f"You are protected from the {shot_map[bp_specific_timing]} kills that target you"
        elif bp_specific_timing:
            if bp_specific_timing == "NX":
                # Use detected inline nights if present, otherwise prompt the user
                if detected_nx_nights:
                    nums = detected_nx_nights
                else:
                    nights_input = input("Enter night numbers for Night-X modifier (comma-separated, e.g. 2,4): ").strip()
                    nums = re.findall(r"\d+", nights_input)

                if nums:
                    if len(nums) == 1:
                        bp_combined = f"You are protected from kills that target you on Night {nums[0]}"
                    elif len(nums) == 2:
                        bp_combined = f"You are protected from kills that target you on Nights {nums[0]} and {nums[1]}"
                    else:
                        bp_combined = "You are protected from kills that target you on Nights " + ", ".join(nums[:-1]) + " and " + nums[-1]
                else:
                    bp_combined = bp_desc.rstrip('.')
            elif bp_specific_timing == "ON":
                bp_combined = "You are protected from kills that target you on odd-numbered nights"
            elif bp_specific_timing == "EN":
                bp_combined = "You are protected from kills that target you on even-numbered nights"
            else:
                timing_text = modifier_abilities.get(bp_specific_timing, "").strip()
                # Make BP description flow after the timing (lowercase first letter)
                bp_desc_flow = bp_desc.rstrip('.')
                bp_desc_flow = bp_desc_flow[0].lower() + bp_desc_flow[1:] if bp_desc_flow else bp_desc_flow
                bp_combined = (timing_text + " " + bp_desc_flow).strip()
        else:
            # No BP-specific timing: leave BP description as-is and let the joiner add punctuation
            bp_combined = bp_desc.rstrip('.')

    # If Bulletproof was parsed as a base role (e.g. player had both MS and BP and BP
    # ended up in base_roles_found), ensure we still include Bulletproof's description
    # even if it wasn't present in the modifiers string. If a timing modifier exists
    # in modifiers_to_use (like 1S) that should apply to BP, attach it and remove it
    # from modifiers_to_use so it doesn't apply to the main role.
    if not bp_combined and "BP" in base_roles_found:
        # Prepare bp_desc_raw from role_abilities
        bp_desc_raw = role_abilities.get("BP", "")
        # Look for timing modifiers in modifiers_to_use
        bp_specific_timing = None
        for t in timing_mods:
            if t in (modifiers_to_use or ""):
                bp_specific_timing = t
                # remove first occurrence from modifiers_to_use
                modifiers_to_use = (modifiers_to_use or "").replace(t, "", 1)
                break

        if bp_desc_raw:
            bp_desc = bp_desc_raw.lstrip(', ').strip()
            # prefer X-shot phrasing when appropriate
            shot_map = {"1S": "first", "2S": "first two", "3S": "first three"}
            if bp_specific_timing in shot_map:
                if bp_specific_timing == "1S":
                    bp_combined = f"You are protected from the {shot_map[bp_specific_timing]} kill that targets you"
                else:
                    bp_combined = f"You are protected from the {shot_map[bp_specific_timing]} kills that target you"
            elif bp_specific_timing:
                if bp_specific_timing == "NX":
                    if detected_nx_nights:
                        nums = detected_nx_nights
                    else:
                        nights_input = input("Enter night numbers for Night-X modifier (comma-separated, e.g. 2,4): ").strip()
                        nums = re.findall(r"\d+", nights_input)

                    if nums:
                        if len(nums) == 1:
                            bp_combined = f"You are protected from kills that target you on Night {nums[0]}"
                        elif len(nums) == 2:
                            bp_combined = f"You are protected from kills that target you on Nights {nums[0]} and {nums[1]}"
                        else:
                            bp_combined = "You are protected from kills that target you on Nights " + ", ".join(nums[:-1]) + " and " + nums[-1]
                    else:
                        bp_combined = bp_desc.rstrip('.')
                elif bp_specific_timing == "ON":
                    bp_combined = "You are protected from kills that target you on odd-numbered nights"
                elif bp_specific_timing == "EN":
                    bp_combined = "You are protected from kills that target you on even-numbered nights"
                else:
                    timing_text = modifier_abilities.get(bp_specific_timing, "").strip()
                    bp_desc_flow = bp_desc.rstrip('.')
                    bp_desc_flow = bp_desc_flow[0].lower() + bp_desc_flow[1:] if bp_desc_flow else bp_desc_flow
                    bp_combined = (timing_text + " " + bp_desc_flow).strip()
            else:
                bp_combined = bp_desc.rstrip('.')
    # If this player is primarily Bulletproof, the role_ability_text already contains
    # the Bulletproof wording (including any X-shot handling). Avoid duplicating it
    # by clearing bp_combined when the primary role is BP.
    if role == "BP":
        bp_combined = ""

    # Safely join pre-modifier (timing), bp modifier text, and main role ability
    # Normalize parts: remove trailing commas from timing/mid pieces so we don't end up with ",,"
    # DEBUG: show internal values for troubleshooting
    # (temporary - remove after verification)
    # print(f"DEBUG: base_roles_found={base_roles_found}, modifiers={modifiers}, modifiers_to_use={modifiers_to_use}, mods_found={mods_found}, bp_desc_raw={bp_desc_raw}, bp_specific_timing={bp_specific_timing}, bp_combined={bp_combined}")
    pre = (pre_modifier_text or "").strip().rstrip(',')
    mid = (bp_combined or "").strip().rstrip(',')
    main = (role_ability_text or "").strip()

    combined_ability_text = ""
    # Build pre+main as one block when there's no BP mid, but if BP exists put it on its own line
    main_clean = (main.lstrip(', ').strip()) if main else ""

    if mid:
        # If there is timing text (pre), include it above BP
        if pre:
            combined_ability_text += pre

        # Insert BP on its own paragraph (ensure it ends with a period)
        mid_line = mid.rstrip('.') + '.'
        if combined_ability_text:
            combined_ability_text += "\n\n" + mid_line
        else:
            combined_ability_text += mid_line

        # After BP paragraph, place the main ability as a new paragraph (capitalize sentence)
        if main_clean:
            # Capitalize the first character for a sentence start
            main_cap = main_clean[0].upper() + main_clean[1:] if len(main_clean) > 1 else main_clean.upper()
            combined_ability_text += "\n\n" + main_cap
    else:
        # No BP mid: preserve original inline joining behavior for pre and main
        if pre:
            combined_ability_text += pre

        if main_clean:
            if combined_ability_text:
                # continuation: lowercase first character
                cont = main_clean[0].lower() + main_clean[1:] if len(main_clean) > 1 else main_clean.lower()
                combined_ability_text += ", " + cont
            else:
                combined_ability_text += main_clean

    rolepm = f'''[area={full_name}]Welcome to {game_name}!
    
You are a [color={colour}][b]{full_name}[/color][/b].
    
    {factional_ability}{combined_ability_text}{post_modifier_text}{neighbor_text}{macho_text}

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