PRICING_PER_M = {
    "claude-sonnet-4": (3.0, 15.0),
    "claude-3-5-sonnet": (3.0, 15.0),
    "claude-3-opus": (15.0, 75.0),
    "claude-3-haiku": (0.25, 1.25),
    "gpt-4.1-mini": (0.4, 1.6),
    "gpt-4.1": (2.0, 8.0),
    "gpt-4o": (2.5, 10.0),
    "gpt-4o-mini": (0.15, 0.6),
    "gpt-4-turbo": (10.0, 30.0),
    "llama3": (0, 0),
    "mistral": (0, 0),
}


def get_model_pricing(model: str) -> tuple[float, float]:
    for prefix, (in_price, out_price) in PRICING_PER_M.items():
        if model.startswith(prefix):
            return in_price, out_price
    return 0, 0


def calculate_cost(token_input: int, token_output: int, model: str) -> float:
    in_price, out_price = get_model_pricing(model)
    return (token_input / 1_000_000 * in_price) + (token_output / 1_000_000 * out_price)


def format_cost(usd: float) -> str:
    if usd == 0:
        return "$0"
    if usd < 0.01:
        return f"${usd:.4f}"
    if usd < 1:
        return f"${usd:.3f}"
    return f"${usd:.2f}"
