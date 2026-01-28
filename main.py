def sort(width, height, length, mass):
    """
    Sorts packages into stacks based on their volume and mass.

    Args:
        width (float): Width of the package in cm.
        height (float): Height of the package in cm.
        length (float): Length of the package in cm.
        mass (float): Mass of the package in kg.

    Returns:
        str: The name of the stack ('STANDARD', 'SPECIAL', 'REJECTED').
    
    Raises:
        ValueError: If dimensions or mass are not positive numbers.
    """
    if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
        raise ValueError("Dimensions and mass must be positive numbers.")

    volume = width * height * length

    is_bulky = (volume >= 1000000) or (width >= 150 or height >= 150 or length >= 150)
    is_heavy = mass >= 20

    if is_bulky and is_heavy:
        return "REJECTED"
    
    if is_bulky or is_heavy:
        return "SPECIAL"
        
    return "STANDARD"