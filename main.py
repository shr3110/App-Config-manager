from core.loader import load_settings
from core.validator import validate

def main():
    settings = load_settings()
    validate(settings)

    print("Application Configuration Loaded")
    print(settings)

if __name__ == "__main__":
    main()
