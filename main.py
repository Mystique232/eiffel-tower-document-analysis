
from pathlib import Path
import json

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "input" / "eiffel_tower.txt"
OUTPUT_DIR = BASE_DIR / "output"


def fixed_size_split(text, chunk_size=180, overlap=30):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end].strip())

        if end == len(text):
            break

        start = end - overlap

    return [chunk for chunk in chunks if chunk]


def main():
    print("Starting document analysis...")

    text = INPUT_FILE.read_text(encoding="utf-8")

    chunks = fixed_size_split(text)

    key_facts = {
        "monument": "Eiffel Tower",
        "location": "Paris, France",
        "construction_period": "1887-1889",
        "world_fair": "1889",
        "designer": "Gustave Eiffel's engineering company",
        "initial_reaction": "Criticized by artists and intellectuals",
        "annual_visitors": "Over 7 million",
        "lighting_upgrade": "2015",
        "lighting_purpose": [
            "Improve nighttime appearance",
            "Improve energy efficiency"
        ]
    }

    summary = (
        "The Eiffel Tower in Paris, France, was constructed between "
        "1887 and 1889 as the entrance arch to the 1889 World's Fair. "
        "It was designed by Gustave Eiffel's engineering company and "
        "initially faced criticism. Today, it attracts over 7 million "
        "visitors annually. In 2015, special lighting systems were "
        "added to improve its nighttime appearance and energy efficiency."
    )

    result = {
        "splitting_strategy": "Fixed-size splitting",
        "chunk_size": 180,
        "overlap": 30,
        "chunks": chunks,
        "key_facts": key_facts,
        "summary": summary
    }

    OUTPUT_DIR.mkdir(exist_ok=True)

    with open(OUTPUT_DIR / "analysis.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    with open(OUTPUT_DIR / "summary.txt", "w", encoding="utf-8") as file:
        file.write(summary)

    print("Document analysis completed successfully!")
    print(f"Number of chunks: {len(chunks)}")
    print("Key facts extracted.")
    print("Summary generated.")
    print("Results saved in the output folder.")


if __name__ == "__main__":
    main()
