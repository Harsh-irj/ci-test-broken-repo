

def load_config():
    raw_data = '{"service": "ci-test", "version": 1}'
    config = json.loads(raw_data)  
    return config

def get_service_name():
    config = load_config()
    return config.get("service")
