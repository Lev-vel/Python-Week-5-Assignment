class Football:
    """A class representing a football with various properties and behaviors."""
    
    # Class attribute
    sport_type = "Association Football"
    
    def __init__(self, brand, size, pressure, material="leather", color="white"):
        """Constructor to initialize football attributes"""
        self.brand = brand  # Public attribute
        self._size = size  # Protected attribute
        self.__pressure = pressure  # Private attribute (PSI)
        self.material = material
        self.color = color
        self._is_inflated = pressure > 0  # Protected attribute
    
    # Public method
    def kick(self, power):
        """Simulate kicking the football"""
        if self._is_inflated:
            distance = power * (self.__pressure / 10)
            print(f"The {self.brand} football was kicked with power {power}! ")
            print(f"It traveled {distance:.1f} meters!")
            return distance
        else:
            print("Can't kick a deflated football! 💨")
            return 0
    
    # Public method
    def bounce(self, height):
        """Simulate bouncing the football"""
        if self._is_inflated:
            bounce_height = height * (self.__pressure / 15)
            print(f"The ball bounced to {bounce_height:.1f} meters!")
            return bounce_height
        else:
            print("The deflated ball barely bounces. ")
            return height * 0.1
    
    # Protected method
    def _check_pressure(self):
        """Check if the ball has proper pressure"""
        if 8 <= self.__pressure <= 16:
            return "Optimal pressure"
        elif self.__pressure < 8:
            return "Needs more air"
        else:
            return "Too much air!"
    
    # Getter method for private attribute
    def get_pressure(self):
        """Get the football's pressure"""
        return self.__pressure
    
    # Setter method for private attribute
    def set_pressure(self, new_pressure):
        """Set the football's pressure"""
        if 0 <= new_pressure <= 20:
            self.__pressure = new_pressure
            self._is_inflated = new_pressure > 0
            print(f"Pressure set to {new_pressure} PSI")
        else:
            print("Pressure must be between 0 and 20 PSI")
    
    # Special method
    def __str__(self):
        """String representation of the football"""
        return f"{self.brand} {self.color} football (Size {self._size})"

# Inheritance layer - Specialized football types
class TrainingFootball(Football):
    """A specialized football for training purposes"""
    
    def __init__(self, brand, size, pressure, durability, material="synthetic", color="orange"):
        super().__init__(brand, size, pressure, material, color)
        self.durability = durability  # Scale of 1-10
        self.training_drills_completed = 0
    
    def complete_drill(self, drill_name):
        """Complete a training drill"""
        print(f"Completed {drill_name} drill with {self.brand} training ball! 🏃‍♂️")
        self.training_drills_completed += 1
        # Durability decreases slightly with each drill
        if self.training_drills_completed % 5 == 0:
            self.durability = max(1, self.durability - 0.5)
            print(f"Durability now at {self.durability}/10")
    
    # Override the kick method
    def kick(self, power):
        """Training balls have different kicking characteristics"""
        if self._is_inflated:
            # Training balls typically have different flight patterns
            distance = power * (self.get_pressure() / 12) * (self.durability / 10)
            print(f"The {self.brand} training ball was kicked! ")
            print(f"It traveled {distance:.1f} meters (durability factor applied)")
            return distance
        else:
            print("Can't kick a deflated training ball!")
            return 0

class MatchFootball(Football):
    """A specialized football for official matches"""
    
    def __init__(self, brand, size, pressure, official_standard, material="premium leather", color="white with black patterns"):
        super().__init__(brand, size, pressure, material, color)
        self.official_standard = official_standard  # e.g., "FIFA Approved"
        self.match_usage_count = 0
    
    def use_in_match(self, match_importance):
        """Use the ball in an official match"""
        importance_factor = {"friendly": 1, "league": 2, "cup": 3, "international": 4}
        self.match_usage_count += importance_factor.get(match_importance, 1)
        print(f"Used {self.brand} match ball in a {match_importance} match! 🏆")
        
        # Premium balls maintain pressure better
        if self.match_usage_count % 5 == 0:
            current_pressure = self.get_pressure()
            self.set_pressure(current_pressure * 0.95)  # Loses 5% pressure every 5 uses
    
    # Override the bounce method
    def bounce(self, height):
        """Match balls have consistent bounce characteristics"""
        if self._is_inflated:
            # Match balls have very predictable bounce
            bounce_height = height * 0.65  # FIFA standard bounce ratio
            print(f"The official match ball bounced predictably to {bounce_height:.1f} meters! ✅")
            return bounce_height
        else:
            print("The match ball needs inflation!")
            return 0

# Activity 2: Polymorphism Challenge! 
class SportsEquipment:
    """Base class for sports equipment with move() method"""
    
    def move(self):
        """Generic movement method"""
        return "The equipment moves in some way"
    
    def display_info(self):
        """Display equipment information"""
        return "Generic sports equipment"

class Football(Football, SportsEquipment):  # Multiple inheritance
    """Football class that also inherits from SportsEquipment"""
    
    def move(self):
        """Football-specific movement"""
        return "The football is kicked through the air! "
    
    def display_info(self):
        """Display football information"""
        return f"{self.brand} football (Size {self._size})"

class Basketball(SportsEquipment):
    """Basketball class"""
    
    def __init__(self, brand, grip_level):
        self.brand = brand
        self.grip_level = grip_level
    
    def move(self):
        """Basketball-specific movement"""
        return "The basketball is dribbled and shot! "
    
    def display_info(self):
        """Display basketball information"""
        return f"{self.brand} basketball (Grip: {self.grip_level}/10)"

class TennisBall(SportsEquipment):
    """Tennis ball class"""
    
    def __init__(self, brand, bounce_factor):
        self.brand = brand
        self.bounce_factor = bounce_factor
    
    def move(self):
        """Tennis ball-specific movement"""
        return "The tennis ball is served and volleyed! "
    
    def display_info(self):
        """Display tennis ball information"""
        return f"{self.brand} tennis ball (Bounce: {self.bounce_factor})"

# Demonstration
if __name__ == "__main__":
    print("=" * 50)
    print("FOOTBALL CLASS DEMONSTRATION")
    print("=" * 50)
    
    # Create regular football
    my_football = Football("Nike", 5, 12, "synthetic", "blue")
    print(my_football)
    my_football.kick(8)
    my_football.bounce(2)
    
    print("\n" + "=" * 50)
    print("INHERITANCE DEMONSTRATION")
    print("=" * 50)
    
    # Create specialized footballs
    training_ball = TrainingFootball("Adidas", 4, 10, 8.5, "rubber", "yellow")
    match_ball = MatchFootball("Puma", 5, 13, "FIFA Quality Pro")
    
    print(f"Training ball: {training_ball}")
    training_ball.complete_drill("passing")
    training_ball.kick(7)
    
    print(f"\nMatch ball: {match_ball}")
    match_ball.use_in_match("league")
    match_ball.bounce(2)
    
    print("\n" + "=" * 50)
    print("POLYMORPHISM DEMONSTRATION")
    print("=" * 50)
    
    # Create different sports equipment
    equipment = [
        Football("Nike", 5, 12),
        Basketball("Spalding", 8),
        TennisBall("Wilson", 1.5)
    ]
    
    # Demonstrate polymorphism
    for item in equipment:
        print(f"{item.display_info()}: {item.move()}")
    
    print("\n" + "=" * 50)
    print("ENCAPSULATION DEMONSTRATION")
    print("=" * 50)
    
    # Show encapsulation in action
    test_ball = Football("Test", 5, 15)
    print(f"Current pressure: {test_ball.get_pressure()} PSI")
    test_ball.set_pressure(10)
    print(f"New pressure: {test_ball.get_pressure()} PSI")
    
    # Try to access protected and private attributes (not recommended)
    print(f"Size (protected): {test_ball._size}")
    # print(test_ball.__pressure)  # This would cause an error