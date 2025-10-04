import random
import time

class WaterPollutionGame:
    def __init__(self):
        self.water_quality = 100
        self.day = 1
        self.score = 0
        self.pollution_facts = {
            "plastic": "Plastic takes 450+ years to decompose and harms marine life!",
            "chemicals": "Chemical runoff kills fish and makes water unsafe to drink!",
            "oil": "Oil spills suffocate aquatic plants and poison animals!",
            "sewage": "Untreated sewage spreads disease and creates dead zones!"
        }
        
    def display_status(self):
        print("\n" + "="*50)
        print(f"DAY {self.day} | Water Quality: {self.water_quality}% | Score: {self.score}")
        print("="*50)
        
        if self.water_quality >= 80:
            print("🌊 Water Status: CLEAN & HEALTHY")
        elif self.water_quality >= 50:
            print("⚠️  Water Status: POLLUTED")
        else:
            print("☠️  Water Status: CRITICALLY CONTAMINATED")
    
    def present_scenario(self):
        scenarios = [
            {
                "situation": "A factory wants to dump chemical waste into the river.",
                "choices": {
                    "1": ("Allow it (saves money)", -20, "chemical"),
                    "2": ("Require proper waste treatment", 10, None)
                    
                }
            },
            {
                "situation": "You see plastic bottles near the water. What do you do?",
                "choices": {
                    "1": ("Ignore them", -10, "plastic"),
                    "2": ("Pick them up and recycle", 15, None)
                }
            },
            {
                "situation": "Your car is leaking oil. Do you...",
                "choices": {
                    "1": ("Drive anyway, it's just a little", -15, "oil"),
                    "2": ("Fix it immediately to prevent runoff", 10, None)
                }
            },
            {
                "situation": "A farm needs to dispose of fertilizer waste.",
                "choices": {
                    "1": ("Let it wash into nearby streams", -18, "chemicals"),
                    "2": ("Use proper disposal methods", 12, None)
                }
            },
            {
                "situation": "You're planning a community event near the lake.",
                "choices": {
                    "1": ("Use disposable plastic cups and plates", -12, "plastic"),
                    "2": ("Use reusable or biodegradable items", 15, None)
                }
            }
        ]
        
        scenario = random.choice(scenarios)
        print(f"\n📋 SCENARIO: {scenario['situation']}")
        
        for key, (choice_text, _, _) in scenario['choices'].items():
            print(f"   {key}. {choice_text}")
        
        while True:
            choice = input("\nYour choice (1 or 2): ").strip()
            if choice in scenario['choices']:
                return scenario['choices'][choice]
            print("Invalid choice. Please enter 1 or 2.")
    
    def apply_choice(self, choice_data):
        choice_text, impact, pollution_type = choice_data
        
        self.water_quality += impact
        self.water_quality = max(0, min(100, self.water_quality))
        
        if impact > 0:
            self.score += impact
            print(f"\n✅ Good choice! Water quality improved by {impact}%")
        else:
            print(f"\n❌ Bad choice! Water quality decreased by {abs(impact)}%")
            if pollution_type and pollution_type in self.pollution_facts:
                print(f"💡 Did you know? {self.pollution_facts[pollution_type]}")
    
    def check_game_over(self):
        if self.water_quality <= 0:
            print("\n" + "="*50)
            print("💀 GAME OVER! The water is too polluted to support life.")
            print(f"You lasted {self.day} days. Final score: {self.score}")
            print("="*50)
            return True
        return False
    
    def check_win(self):
        if self.day > 10 and self.water_quality >= 70:
            print("\n" + "="*50)
            print("🎉 CONGRATULATIONS! You kept the water clean!")
            print(f"Final Water Quality: {self.water_quality}%")
            print(f"Final Score: {self.score}")
            print("="*50)
            return True
        return False
    
    def play(self):
        print("\n🌊 WATER POLLUTION GAME 🌊")
        print("\nMission: Make choices that protect our water for 10 days!")
        print("Keep water quality above 0% to win.\n")
        input("Press Enter to start...")
        
        while self.day <= 10:
            self.display_status()
            choice_data = self.present_scenario()
            self.apply_choice(choice_data)
            
            if self.check_game_over():
                break
            
            self.day += 1
            
            if self.day <= 10:
                input("\nPress Enter for next day...")
        
        if not self.check_game_over():
            self.check_win()
        
        print("\n💧 Remember: Every choice matters for our water!")
        print("Small actions lead to big changes. Protect our water! 💙")

if __name__ == "__main__":
    game = WaterPollutionGame()
    game.play()
