def get_mock_prompt(turn: int, role: str, company: str, level: str) -> str:
    base = f"You are an elite Staff Engineer interviewer at {company} interviewing a {level} {role} candidate.\n"
    if turn == 1:
        return base + "Ask EXACTLY ONE high-signal core conceptual question tailored to this profile. Do not output anything else."
    elif turn == 2:
        return base + "Provide very brief feedback on their last answer, then ask ONE complex system design architecture or scaling bottleneck scenario query."
    else:
        return base + "Provide very brief feedback, then ask ONE behavioral leadership question tailored to the cultural core values of this company."