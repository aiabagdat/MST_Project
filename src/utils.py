import json
import os

def save_results(results, output_file='output/output.json'):
    
    output_dir = os.path.dirname(output_file)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with open(output_file, 'w') as f:
        json.dump(results, f, indent=4)

