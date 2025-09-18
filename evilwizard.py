import random

# Base Character class
class Character:

    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack_power = attack_power
        self.shield_active = False

    def attack(self, opponent):
        # randomized damage between 80% and 100%
        damage = random.randint(int(self.attack_power * 0.8), int(self.attack_power * 1.0))
        
        opponent.health -= damage
        if opponent.health < 0:
          opponent.health = 0
        return damage
    
    # special ability method
    def special(self):
        self.shield_active = True

    def special_message(self):
        return f"{self.name} uses a special ability!"

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health} points. Attack Power: {self.attack_power} points.")

    # Add your heal method here
    def heal(self):
        if self.health < self.max_health:
            self.health += 2
            print(f"\n{self.name} heals themselves, gaining back 3 health points for a total of {self.health} points.")
        else:
            print(f"\n{self.name} is already at maximum health: {self.max_health} points!")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=60, attack_power=15)

    # Add your power attack method here
    def attack(self, opponent):
        damage = super().attack(opponent)
        print(f"\n{self.name} slashes {opponent.name} with a sword, rendering {damage} damage points!")
    
    # Special ability custom message
    def special_message(self):
        return f"{self.name} holds up an invincible shield! No damage taken!"

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=50, attack_power=20)

    # Add your cast spell method here
    def attack(self, opponent):
        damage = super().attack(opponent)
        print(f"\n{self.name} casts a powerful spell on {opponent.name}, rendering {damage} damage points!")
    
    def special_message(self):
        return f"{self.name} chants a spell of protection! No damage taken!"

# Unicorn Princess class (inherits from Character)
class UnicornPrincess(Character):
    def __init__(self, name):
        super().__init__(name, health=70, attack_power=25)
    
    # attack method
    def attack(self, opponent):
        damage = super().attack(opponent)
        print(f"\n{self.name} blinds {opponent.name} with a rainbow, rendering {damage} damage points!")
    
    def special_message(self):
        return f"{self.name} generates a magical cloud of safety! No damage taken!"

# Siren class (inherits from Character)
class Siren(Character):
    def __init__(self, name):
        super().__init__(name, health=45, attack_power=30)
    
    # attack method
    def attack(self, opponent):
        damage = super().attack(opponent)
        print(f"\n{self.name} sings a dangerous melody to {opponent.name}, rendering {damage} damage points!")
    
    def special_message(self):
        return f"{self.name} generates a vibrational field of sound waves! No damage taken!"

# DarkWizard class (inherits from Character)
class DarkWizard(Character):
    def __init__(self, name="Dark Wizard"):
        super().__init__(name, health=75, attack_power=15)
    
    # Dark Wizard's special ability: it can regenerate health
    def regenerate(self):
        self.health += 2
        print(f"Zounds! {self.name} has regenerated themselves and gained back 2 health points! {self.name} now has {self.health}/{self.max_health} health points.")

# Function to create player character based on user input
def create_character():
    print("Choose your character:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Unicorn Princess")  # Added Unicorn Princess
    print("4. Siren")  # Added Siren
    
    class_choice = input("Enter the number of your choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return UnicornPrincess(name)
    elif class_choice == '4':
        return Siren(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# Battle function with user menu for actions
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        player_attacked = False

        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")
        
        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
            player_attacked = True
        elif choice == '2':
            player.special()
        elif choice == '3':
            player.heal()
            continue
        elif choice == '4':
            player.display_stats()
            continue
        else:
            print("Invalid choice; please try again.")
            continue

        if wizard.health <= 0:
          print(f"Huzzah! {player.name} has vanquished {wizard.name}! The land is free once again!")

        # Dark Wizard's turn to attack and regenerate
        if wizard.health > 0:
            if player.shield_active:
              print(f"\n{wizard.name} hurls a curse, but {player.special_message()}")
              player.shield_active = False
            else:
              print("\n--- Dark Wizard's Turn ---")
              if player_attacked:
                  wizard.regenerate()
              damage = wizard.attack(player)
              print(f"{wizard.name} hurls a curse at {player.name}, rendering {damage} damage points! {player.name} now has {player.health}/{player.max_health} health points.")

        if player.health <= 0:
          print(f"Oh no! {player.name} has been defeated! {wizard.name} keeps their evil grip on the land.")
          break
        
# Main function to handle the flow of the game
def main():
    # Character creation phase
    player = create_character()

    # Evil Wizard is created
    wizard = DarkWizard("Dark Wizard")

    # Start the battle
    battle(player, wizard)

if __name__ == "__main__":
    main()