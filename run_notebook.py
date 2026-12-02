import sys
import os

NOTEBOOK = "RobustDataPreprocessingPipelineonTitanicDataset.ipynb"

try:
    import nbformat
    from nbconvert.preprocessors import ExecutePreprocessor
except Exception as e:
    print("Required packages for executing notebooks are missing.")
    print("Install them with:\n  pip install nbformat nbconvert jupyter\nor run: pip install -r requirements.txt")
    sys.exit(1)

path = os.path.dirname(__file__)
nb_path = os.path.join(path, NOTEBOOK)

if not os.path.exists(nb_path):
    print(f"Notebook not found: {nb_path}")
    sys.exit(1)

with open(nb_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

ep = ExecutePreprocessor(timeout=600, kernel_name='python3')

print(f"Executing notebook: {NOTEBOOK}")
try:
    ep.preprocess(nb, {'metadata': {'path': path}})
    out_path = os.path.join(path, 'executed_' + NOTEBOOK)
    with open(out_path, 'w', encoding='utf-8') as f:
        nbformat.write(nb, f)
    print(f"Execution completed — saved to {out_path}")
except Exception as e:
    print("Error during notebook execution:")
    import traceback
    traceback.print_exc()
    sys.exit(1)
