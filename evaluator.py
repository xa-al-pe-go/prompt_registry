#!/usr/bin/env python3
import json, sys, argparse, pathlib

def has_core_chain(core):
    return isinstance(core, list) and len(core) == 3

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True, help="path to model output JSON")
    ap.add_argument("--golden", required=False, help="optional golden JSONL to compare")
    args = ap.parse_args()

    with open(args.output) as f:
        data = json.load(f)

    score = {
        "json_valid": True,
        "single_problem_focus": "pain_point" in data and isinstance(data["pain_point"], str) and len(data["pain_point"])>0,
        "core_model_chain": has_core_chain(data.get("core_model", [])),
        "three_principles": isinstance(data.get("design_principles"), list) and len(data["design_principles"])==3
    }

    if args.golden:
        want = []
        with open(args.golden) as gf:
            for line in gf:
                want.append(json.loads(line))
        # naive check: if any golden core_model matches, count as pass
        expected_cores = [g["expect"]["core_model"] for g in want if "expect" in g and "core_model" in g["expect"]]
        score["golden_match"] = any(ec == data.get("core_model") for ec in expected_cores)
    else:
        score["golden_match"] = None

    print(json.dumps(score, indent=2))

if __name__ == "__main__":
    main()
