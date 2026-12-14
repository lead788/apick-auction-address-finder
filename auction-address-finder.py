#!/usr/bin/env python3
"""주소로 경매 물건 찾기 — 주소(지번·도로명 일부)로 진행 중인 경매 물건을 찾아 일치 점수와 함께 목록으로 보여 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
