import os
import sys


def main():
    app_name = os.getenv("APP_NAME", "DevOps Learning")
    environment = os.getenv("APP_ENV", "development")
    db_host = os.getenv("DB_HOST", "localhost")
    db_password = os.getenv("DB_PASSWORD")
    debug = os.getenv("DEBUG", "false").lower() == "true"

    valid_environments = [
        "development",
        "staging",
        "production"
    ]

    if environment not in valid_environments:
        print("ERROR: Invalid environment")
        sys.exit(1)

    if not db_password:
        print("ERROR: Database password is missing")
        sys.exit(1)

    if environment == "production" and debug:
        print("ERROR: Debug mode must be disabled")
        sys.exit(1)

    print("Application configuration")
    print("-------------------------")
    print(f"Application: {app_name}")
    print(f"Environment: {environment}")
    print(f"Database host: {db_host}")
    print(f"Debug mode: {debug}")
    print("Database password: Configured")
    print("Configuration validation passed")


if __name__ == "__main__":
    main()
