import os

def get_config():
    return {
        "region": os.getenv("AWS_REGION", "ap-southeast-1"),
        "api_key": os.getenv("INTERNAL_API_KEY"),
    }

if __name__ == "__main__":
    print(get_config())
