"""Calculate the CartLens index for already normalised signals."""
def disappointment_index(low_rating, negative_language):
    if not (0 <= low_rating <= 1 and 0 <= negative_language <= 1):
        raise ValueError("Both inputs must be between 0 and 1")
    return 100 * (0.7 * low_rating + 0.3 * negative_language)


if __name__ == "__main__":
    for label, rating, wording in [("Sample A", 0.8, 0.2), ("Sample B", 0.2, 0.8)]:
        print(f"{label} = {disappointment_index(rating, wording):.1f} / 100")
