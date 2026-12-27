import random
import time

AUTHOR = "jeremyjpj0916"

SENTENCES = (
    "A tiny robot swept the moon dust off its boots.",
    "The last train to the coast leaves at midnight.",
    "Two sparrows shared a seat on the garden fence.",
    "Rain tapped the roof while the kettle boiled.",
    "My cat hid a blue sock under the piano.",
    "At dawn, a fox crossed the empty tennis court.",
)


def accuracy(sentence, typed):
    """Count each insertion, deletion or substitution as one mistake."""
    # One missed letter should not count every later letter as a typo.
    previous = list(range(len(sentence) + 1))
    for row, actual in enumerate(typed, start=1):
        current = [row]
        for col, expected in enumerate(sentence, start=1):
            current.append(min(
                previous[col] + 1,
                current[col - 1] + 1,
                previous[col - 1] + (actual != expected),
            ))
        previous = current
    return 100 * (1 - previous[-1] / max(len(sentence), len(typed)))


def run():
    print(f"=== Speed Typing Test by {AUTHOR} ===")
    print("Copy the sentence exactly, including capitals and punctuation.")
    print("Speed counts five typed characters as one word.")
    if input("Press Enter to start or Q to go back: ").strip().lower() == "q":
        return

    sentence = random.choice(SENTENCES)
    print(sentence, flush=True)
    start = time.perf_counter()
    typed = input()
    elapsed = time.perf_counter() - start

    if not typed.strip():
        print("Nothing typed. Try again when you're ready.")
        return

    wpm = len(typed) / 5 * 60 / elapsed if elapsed > 0 else 0
    print(f"Time: {elapsed:.2f} seconds")
    print(f"Speed: {wpm:.1f} WPM")
    print(f"Accuracy: {accuracy(sentence, typed):.1f}%")
