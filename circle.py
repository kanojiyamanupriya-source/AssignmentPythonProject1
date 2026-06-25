
def calculate_diameter_circle(radius: float) -> float:
    """Calculates the diameter of a circle given its radius.
    Args:
        radius (float): The radius of the circle. Must be non-negative.
    Returns:
        float: The diameter of the circle, or -1.0 if the radius is negative.
    """
    if radius < 0:
        return -1.0

    return radius * 2
print(f"the diameter of circle is {calculate_diameter_circle(2)}")