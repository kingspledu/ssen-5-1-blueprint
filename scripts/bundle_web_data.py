import json
import os

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"


def load_json(rel):
    with open(os.path.join(BASE_DIR, rel), "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    bundle = {
        "manifest": load_json("manifest.json"),
        "metadata": load_json("data/original/book_metadata.json"),
        "original": load_json("data/original/original_textbook_master.json"),
        "generated": load_json("data/generated/new_edition_p49_55.json"),
        "architecture": load_json("data/architecture/book_architecture.json"),
        "colors": load_json("data/design/colors.json"),
        "typography": load_json("data/design/typography.json"),
        "components": load_json("data/components/components.json"),
        "learning_rules": load_json("data/learning/math_concept_rules.json"),
        "number_constraints": load_json("data/learning/number_constraint_rules.json"),
    }
    for rel_out in ["blueprint_bundle.js", "web/blueprint_bundle.js"]:
        out_path = os.path.join(BASE_DIR, rel_out)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("window.BLUEPRINT_DATA = ")
            json.dump(bundle, f, ensure_ascii=False)
            f.write(";\n")
    print("Bundled root blueprint_bundle.js and web/blueprint_bundle.js successfully.")


if __name__ == "__main__":
    main()
