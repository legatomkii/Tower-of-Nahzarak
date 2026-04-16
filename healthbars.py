import os

os.system("")

#creates class for health bars for both player and enemies
class HealthBar:
    symbol_remaining: str = "█"
    symbol_lost: str = "_"
    barrier = "|"
    colors: dict = {"red": "\033[91m",
                    "purple": "\33[95m]", 
                    "blue": "\033[94m", 
                    "blue2": "\33[36m",
                    "blue3": "\33[96m",
                    "green": "\033[92m",
                    "green2": "\33[32m",
                    "brown": "\33[33m",
                    "yellow": "\033[93m",
                    "grey": "\33[37m",
                    "default": "\033[0m"
                    }
    
    def __init__(self, entity, length: int = 20, is_colored: bool = True, color: str = ""):
        self.entity = entity
        self.length = length
        self.max_value = entity.health_max
        self.current_value = entity.health

        self.is_colored = is_colored
        self.color = self.colors.get(color) or self.colors["default"]

    def update(self):
        self.current_value = self.entity.health

    def draw(self):
        remaining_bars = round(self.current_value / self.max_value * self.length)
        lost_bars = self.length - remaining_bars
        health_line = f"{self.entity.name}'s HEALTH: {self.entity.health}/{self.entity.health_max}"
        bar_line = (
            f"{self.barrier}"
            f"{self.color if self.is_colored else ''}"
            f"{remaining_bars * self.symbol_remaining}"
            f"{lost_bars * self.symbol_lost}"
            f"{self.colors['default'] if self.is_colored else ''}"
            f"{self.barrier}"
        )
        return f"{health_line}\n{bar_line}"
