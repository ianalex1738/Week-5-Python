class Smartphone:
    def __init__(self, brand, model, battery_level=100):
        self.brand = brand
        self.model = model
        self.battery_level = battery_level
        self.is_on = False
    
    def turn_on(self):
        if self.battery_level > 0:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON!")
        else:
            print("Battery is dead! Please charge first.")
    
    def turn_off(self):
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF!")
    
    def use_phone(self, minutes):
        if self.is_on and self.battery_level > 0:
            battery_drain = minutes * 2  # 2% per minute
            self.battery_level = max(0, self.battery_level - battery_drain)
            print(f"Used phone for {minutes} minutes. Battery: {self.battery_level}%")
        else:
            print("Phone is off or battery is dead!")
    
    def charge(self):
        self.battery_level = 100
        print(f"{self.brand} {self.model} is fully charged!")
    
    def __str__(self):
        return f"{self.brand} {self.model} (Battery: {self.battery_level}%)"

# Gaming phone inherits from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_level=100, cooling_system=True):
        super().__init__(brand, model, battery_level)
        self.cooling_system = cooling_system
        self.gaming_mode = False
    
    def activate_gaming_mode(self):
        if self.is_on:
            self.gaming_mode = True
            print("🎮 Gaming mode activated! Performance boosted!")
        else:
            print("Turn on the phone first!")
    
    def play_game(self, minutes):
        if self.gaming_mode:
            # Gaming drains battery faster
            battery_drain = minutes * 5
            self.battery_level = max(0, self.battery_level - battery_drain)
            print(f"🎮 Played game for {minutes} minutes. Battery: {self.battery_level}%")
        else:
            print("Activate gaming mode first!")

# Camera phone inherits from Smartphone
class CameraPhone(Smartphone):
    def __init__(self, brand, model, battery_level=100, megapixels=48):
        super().__init__(brand, model, battery_level)
        self.megapixels = megapixels
        self.photos_taken = 0
    
    def take_photo(self):
        if self.is_on and self.battery_level > 5:
            self.battery_level -= 1
            self.photos_taken += 1
            print(f"📸 Photo taken! ({self.megapixels}MP) - Total photos: {self.photos_taken}")
        else:
            print("Phone is off or battery too low for camera!")

# Demo usage
if __name__ == "__main__":
    print("=== Smartphone Demo ===")
    
    # Create different phone objects
    regular_phone = Smartphone("Apple", "iPhone 15")
    gaming_phone = GamingPhone("ASUS", "ROG Phone 8", cooling_system=True)
    camera_phone = CameraPhone("Google", "Pixel 8", megapixels=64)
    
    phones = [regular_phone, gaming_phone, camera_phone]
    
    # Demonstrate polymorphism - same method, different behaviors
    for phone in phones:
        print(f"\n--- Testing {phone} ---")
        phone.turn_on()
        phone.use_phone(10)
        
        # Special methods for inherited classes
        if isinstance(phone, GamingPhone):
            phone.activate_gaming_mode()
            phone.play_game(5)
        
        if isinstance(phone, CameraPhone):
            phone.take_photo()
            phone.take_photo()
        
        print(f"Final status: {phone}")
        print("-" * 30)