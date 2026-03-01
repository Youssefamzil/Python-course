full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):

    # Name checks
    if not isinstance(name, str):
        return "The character name should be a string"
    if name == '':
        return "The character should have a name"
    if len(name) > 10:
        return "The character name is too long"
    if " " in name:
        return "The character name should not contain spaces"

    # Stats list
    stats = [strength, intelligence, charisma]

    # Stats type check
    if not all(isinstance(stat, int) for stat in stats):
        return "All stats should be integers"

    # Stats min/max
    if any(s < 1 for s in stats):
        return "All stats should be no less than 1"
    if any(s > 4 for s in stats):
        return "All stats should be no more than 4"

    # Stats sum
    if sum(stats) != 7:
        return "The character should start with 7 points"

    # Build visual dots
    strength_dots = full_dot * strength + empty_dot * (10 - strength)
    intelligence_dots = full_dot * intelligence + empty_dot * (10 - intelligence)
    charisma_dots = full_dot * charisma + empty_dot * (10 - charisma)

    # Return formatted string
    return f"{name}\nSTR {strength_dots}\nINT {intelligence_dots}\nCHA {charisma_dots}"


print(create_character('ren', 4, 2, 1))