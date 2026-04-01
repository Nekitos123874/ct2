from game_module import (
    load_gallows_frames, load_words, initialize_game,
    display_gallows, display_word_state, display_hint,
    display_guessed_letters, process_guess, get_game_status,
    get_current_word, get_guessed_letters, write_letter,
    letter_reapeated, enter_letter, status_win, status_lose, attempts
)

load_gallows_frames()
load_words()
initialize_game()

while True:
    Status = get_game_status()
            
    if Status['game_over']:
        if Status['game_won']:
            print(display_gallows())
            status_win(Status['word'])
        else:
            print(display_gallows())
            status_lose(Status['word'])
        break
    print("\n" + "="*50)
    print(display_gallows())
    display_word_state()
    display_hint()
    display_guessed_letters()
    attempts(Status['max_mistakes'], Status['mistakes'])
             
    guess = enter_letter()
    if len(guess) == 1 and guess.isalpha():
        result = process_guess(guess)
        if result == "already_guessed":
            letter_reapeated(guess)
        else:
            write_letter()
