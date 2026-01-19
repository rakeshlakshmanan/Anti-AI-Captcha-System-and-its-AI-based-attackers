import random
import json
import os
from typing import Dict, Tuple

class IllusionCaptcha:

    def __init__(self, json_path=None):
        if json_path is None:
            json_path = os.path.join("app", "dataset", "illusions", "illusions.json")
        with open(json_path, 'r', encoding='utf-8') as f:
            illusion_list = json.load(f)
        self.illusions = {item['id']: item for item in illusion_list}

    def get_random_challenge(self, difficulty: str = None) -> Dict:
        if difficulty:
            filtered = {k: v for k, v in self.illusions.items()
                        if v['difficulty'] == difficulty}
            if not filtered:
                filtered = self.illusions
        else:
            filtered = self.illusions

        illusion_key = random.choice(list(filtered.keys()))
        challenge = self.illusions[illusion_key].copy()
        challenge['id'] = illusion_key
        options = challenge['options'].copy()
        random.shuffle(options)
        challenge['shuffled_options'] = options

        return challenge

    def get_multiple_challenges(self, count: int = 3, difficulty: str = None) -> list:
        if difficulty:
            filtered = {k: v for k, v in self.illusions.items()
                        if v['difficulty'] == difficulty}
        else:
            filtered = self.illusions

        count = min(count, len(filtered))
        selected_keys = random.sample(list(filtered.keys()), count)
        challenges = []

        for key in selected_keys:
            challenge = filtered[key].copy()
            challenge['id'] = key
            options = challenge['options'].copy()
            random.shuffle(options)
            challenge['shuffled_options'] = options
            challenges.append(challenge)

        return challenges

    def validate_answer(self, illusion_id: str, user_answer: str) -> Tuple[bool, str]:
        if illusion_id not in self.illusions:
            return False, "Unknown challenge"

        correct_answer = self.illusions[illusion_id]['correct']
        is_correct = user_answer.strip() == correct_answer

        return is_correct, correct_answer

    def get_challenge_by_id(self, illusion_id: str) -> Dict:
        if illusion_id in self.illusions:
            challenge = self.illusions[illusion_id].copy()
            challenge['id'] = illusion_id
            options = challenge['options'].copy()
            random.shuffle(options)
            challenge['shuffled_options'] = options
            return challenge
        return None

# Convenience function
def get_illusion_challenge(difficulty: str = None) -> Dict:
    generator = IllusionCaptcha()
    return generator.get_random_challenge(difficulty)
