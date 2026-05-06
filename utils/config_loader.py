import yaml

def load_config(dataset_name):
    with open(f"config/config_{dataset_name}.yaml", "r") as file:
         return yaml.safe_load(file)