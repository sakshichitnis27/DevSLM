import json
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[1]


def read_jsonl(path):
    lines = path.read_text().splitlines()
    if any(not line.strip() for line in lines):
        raise AssertionError(f"blank JSONL line in {path}")
    return [json.loads(line) for line in lines]


class DataIntegrityTests(unittest.TestCase):
    def test_training_and_validation_are_chat_format(self):
        for name in ("train", "valid"):
            for row in read_jsonl(ROOT / "data" / f"{name}.jsonl"):
                self.assertEqual([m["role"] for m in row["messages"]], ["system", "user", "assistant"])

    def test_held_out_ids_are_unique(self):
        rows = []
        for path in sorted((ROOT / "evaluation").glob("benchmark*.jsonl")):
            rows.extend(read_jsonl(path))
        ids = [row["id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))

    def test_no_exact_prompt_leakage(self):
        training = read_jsonl(ROOT / "data" / "train.jsonl") + read_jsonl(ROOT / "data" / "valid.jsonl")
        benchmark = []
        for path in sorted((ROOT / "evaluation").glob("benchmark*.jsonl")):
            benchmark.extend(read_jsonl(path))
        train_prompts = {row["messages"][1]["content"].strip().lower() for row in training}
        test_prompts = {row["prompt"].strip().lower() for row in benchmark}
        self.assertFalse(train_prompts & test_prompts)


if __name__ == "__main__":
    unittest.main()
