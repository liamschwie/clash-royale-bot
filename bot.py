import subprocess
import pyautogui # type: ignore
import random
import time

def switchWindow():
    """Switch to iPhone Mirroring app window."""
    script = 'tell application "iPhone Mirroring" to activate'
    subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
    time.sleep(0.5)

def gameQueuing():
    """Waiting to queue an opponent"""
    while True:
        try:
            # Try to find the button. If found, continue waiting.
            pyautogui.locateOnScreen("cancel_button.png", confidence=0.9)
            print("[-] Waiting for opponent")
            time.sleep(0.3) # Add a small delay to avoid spamming checks
        except pyautogui.ImageNotFoundException:
            # If the button is not found, it means the queue is over.
            break

def gameLoaded():
    """Check if the emote button is visible."""
    while True:
        try:
            pyautogui.locateOnScreen("emote_button.png", confidence=0.8)
            # If the emote button is found, the game has loaded.
            print("[+] Emote button located, game is ready.")
            break
        except pyautogui.ImageNotFoundException:
            # If the emote button is not yet visible, wait and try again.
            print("[-] Waiting for game to load...")
            time.sleep(0.3)

def masteryCard():
    """
    Checks if a mastery card is available. If so, plays it.
    If not, plays a random card from the deck at a random location.
    """
    # Define coordinates for card placement on the field
    left_side = [(59, 479), (101, 477), (86, 495)]
    right_side = [(308, 464), (328, 477), (314, 494)]
    all_possible_placements = left_side + right_side

    try:
        # --- TRY TO PLAY THE MASTERY CARD ---
        mastery_card_center = pyautogui.locateCenterOnScreen("mega_knight.png", confidence=0.9)
        print("[+] Mastery card found. Selecting it.")
        
        # Select the mastery card (with Retina fix)
        pyautogui.click(mastery_card_center.x / 2, mastery_card_center.y / 2)
        time.sleep(0.3) # Wait for game to register selection
        
        # Choose a random placement for the mastery card
        chosen_placement = random.choice(all_possible_placements)
        
        # Place the card (with Retina fix)
        pyautogui.click(chosen_placement[0] / 2, chosen_placement[1] / 2)
        print(f"[+] Mastery card played at {chosen_placement}.")

    except pyautogui.ImageNotFoundException:
        # --- THIS BLOCK RUNS IF MASTERY CARD IS NOT FOUND ---
        print("[-] Mastery card not found. Playing a random card instead.")
        
        # Define the coordinates for the four cards in your hand
        card_locations = [
            (127, 832),  # Card 1
            (202, 833),  # Card 2
            (278, 831),  # Card 3
            (347, 836)   # Card 4
        ]
        
        # Choose one of the four cards randomly
        chosen_card = random.choice(card_locations)
        print(f"[-] Randomly selected card at coordinates: {chosen_card}")
        
        # <<<--- FIRST CLICK: Selects the card from your hand ---<<<
        pyautogui.click(chosen_card[0], chosen_card[1])
        time.sleep(0.3) # Wait for game to register selection
        
        # Choose a random placement on the field
        chosen_placement = random.choice(all_possible_placements)
        print(f"[-] Placing card at random coordinates: {chosen_placement}")
        
        # <<<--- SECOND CLICK: Places the selected card on the field ---<<<
        pyautogui.click(chosen_placement[0], chosen_placement[1])
        print("[+] Random card has been played.")


def main():
    battle_number = 0
    switchWindow()

    while True:
        print(f"Starting Battle {battle_number}")
        print("===================")

        # Click battle button
        pyautogui.click(180, 760)
        print("[+] Pressed Battle")
        time.sleep(0.5)

        # Wait through loading screen
        gameQueuing()

        # Queued opponent, game should start shortly
        print("[+] Found opponent")

        # Wait for game to fully load in
        gameLoaded()

        # Game has officially started
        print("[+] Battle loaded.")

        # Play the game until it is over
        while True:
            try:
                OK_button = pyautogui.locateCenterOnScreen("OK_button.png", confidence=0.9)
                print("[+] Game is over. Clicking OK button.")
                pyautogui.click(OK_button.x / 2, OK_button.y / 2)
                break
            except pyautogui.ImageNotFoundException:
                pass
            print("[-] Game in progress, checking for mastery card...")
            masteryCard()

            print("[-] Waiting for a few seconds before next move...")
            time.sleep(3)

        # Back on main screen
        print("[+] Back to main screen.")
        sleep_duration = random.uniform(5, 21)
        print(f"Waiting for {sleep_duration:.2f} seconds...")
        time.sleep(sleep_duration)
        
        battle_number += 1
    

if __name__ == "__main__":
    main()