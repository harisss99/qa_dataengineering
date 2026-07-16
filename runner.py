import os

from config import scripts_validation_path

script_folder = scripts_validation_path
items = [f for f in os.listdir(script_folder) if f.endswith('.py')]

for program in items:
    print(f"Executing: {program}")
    program_path = os.path.join(script_folder, program)

    if os.path.exists(program_path):

        os.system(f'python {program_path}')
    else:
        print(f"File {program} does not exist.")
