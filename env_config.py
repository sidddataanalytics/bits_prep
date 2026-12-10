import os


def load_config() -> dict:
    return {
        "api_key": os.environ.get("LLM_API_KEY", ""),      # never hard-code keys in code
        "model": os.environ.get("LLM_MODEL", "small-model"),
        "monthly_cap_inr": int(os.environ.get("MONTHLY_CAP_INR", "3500")),
    }


if __name__ == "__main__":
    cfg = load_config()
    print("Model:", cfg["model"], "| Cap:", cfg["monthly_cap_inr"], "| Key set:", bool(cfg["api_key"]))
